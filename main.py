import time
from extraction.github_content_extract import fetch_github_repo_contents
from similarityScore.get_similarity_score import SimilarityScore
from summary.map_reduce_summary import Summary
from db.chroma_db import retrieve_from_chroma
from flask import Flask, request, render_template
from config import GITHUB_ACCESS_TOKEN
from utils.model import LLM, EMBEDDING
import logging
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)

# Define model inside model.py
llm = LLM.llm
embedding = EMBEDDING.embedding

# Calling the functions
similarity_score = SimilarityScore(llm, embedding)
summarize_repo = Summary(llm, embedding)


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        repo_url = request.form['repo_url']
        github_api_token = GITHUB_ACCESS_TOKEN

        # Fetch the content from git repo
        files_dict = fetch_github_repo_contents(repo_url, github_api_token)

        # Generate Summary
        summary_text = summarize_repo.get_repository_summary(files_dict, repo_url)

        return summary_text

    return render_template('index.html')


@app.route('/health')
def health():
    return 'OK', 200

@app.route("/similarity", methods=['GET', 'POST'])
def get_lang_evaluation():
    data = request.json
    source_url = data.get("prediction_summary")
    target_url = data.get("reference_summary")

    # Retrieve summary from DB
    retrieve_summary_from_db = retrieve_from_chroma()

    if source_url:
        input_url = source_url
        if input_url in retrieve_summary_from_db:
            # If found, set prediction_summary_value to the corresponding summary
            source_url_summary = retrieve_summary_from_db[input_url]
        else:
            # Fetch the content from git repo and generate summary
            files_dict = fetch_github_repo_contents(source_url, GITHUB_ACCESS_TOKEN)
            source_url_summary = summarize_repo.get_repository_summary(files_dict, source_url)

    target_url_summaries = []
    target_urls = []

    # If no reference_summary provided, retrieve all summaries from the database except the source_url summary
    if not target_url:
        for url, summary in retrieve_summary_from_db.items():
            if url != source_url:
                target_url_summaries.append(summary)
                target_urls.append(url)
    else:
        for target_git_url in target_url:
            if target_git_url != source_url:
                if target_git_url in retrieve_summary_from_db:
                    target_url_summaries.append(retrieve_summary_from_db[target_git_url])
                    target_urls.append(target_git_url)
                else:
                    # Fetch the content from git repo and generate summary
                    files_dict = fetch_github_repo_contents(target_git_url, GITHUB_ACCESS_TOKEN)
                    summary = summarize_repo.get_repository_summary(files_dict, target_git_url)
                    retrieve_summary_from_db[target_git_url] = summary
                    target_url_summaries.append(summary)
                    target_urls.append(target_git_url)

    # Get metrics scores
    get_metrics_score = []
    for target_summary, target_url in zip(target_url_summaries, target_urls):
        metrics_score = similarity_score.get_similarity_metrics(source_url_summary, target_summary, source_url, target_url)
        get_metrics_score.extend(metrics_score)

    return get_metrics_score


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=8080)
