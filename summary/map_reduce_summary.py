import random
import time
from langchain.chains import LLMChain, MapReduceDocumentsChain, ReduceDocumentsChain, StuffDocumentsChain
from langchain.prompts import PromptTemplate
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.schema import Document
from utils.prompt import map_template, reduce_template, final_prompt_template
from utils.clustering_github_data import cluster_git_data
from db.chroma_db import store_in_chroma, display_summaries, retrieve_from_chroma
from langchain_core.language_models import BaseLanguageModel
from langchain_core.embeddings import Embeddings


class Summary:
    def __init__(self, llm: BaseLanguageModel, embedding: Embeddings):
        self.llm = llm
        self.embedding = embedding

    def get_repository_summary(self, files_dict, repo_url):
        if not files_dict:
            return None

        # If summary already exist just retrieve from chroma db
        summaries = retrieve_from_chroma()
        if repo_url in summaries:
            summary_text = summaries[repo_url]
            print(f"Summary for {repo_url} already exists in ChromaDB.")
            return summary_text

        # Cluster git repo data
        clusters = cluster_git_data(files_dict)

        # Define prompt for map-reduce from prompt.py
        map_prompt = PromptTemplate.from_template(map_template)
        reduce_prompt = PromptTemplate.from_template(reduce_template)

        summaries = []

        map_chain = LLMChain(llm=self.llm, prompt=map_prompt)
        reduce_chain = LLMChain(llm=self.llm, prompt=reduce_prompt)

        combine_documents_chain = StuffDocumentsChain(llm_chain=reduce_chain, document_variable_name="docs")
        reduce_documents_chain = ReduceDocumentsChain(combine_documents_chain=combine_documents_chain,
                                                      token_max=10000)

        map_reduce_chain = MapReduceDocumentsChain(llm_chain=map_chain,
                                                   reduce_documents_chain=reduce_documents_chain,
                                                   document_variable_name="docs", return_intermediate_steps=False)

        for cluster_id, cluster_file in clusters.items():
            sample_size = min(5, len(cluster_file))
            sampled_files = random.sample(cluster_file, sample_size)

            files_contents_list = []
            for file_name in sampled_files:
                files_contents_list.append(f"File: {file_name}\n{files_dict[file_name]}")

            files_contents = "\n".join(files_contents_list)

            text_splitter = RecursiveCharacterTextSplitter(chunk_size=10000, chunk_overlap=200)
            chunks = text_splitter.split_text(files_contents)

            documents = [Document(page_content=chunk) for chunk in chunks]

            try:
                result = map_reduce_chain.invoke({"input_documents": documents}, return_only_outputs=True)
                summaries.append(result["output_text"])
            except Exception as e:
                print(f"Error generating summary for cluster {cluster_id}: {e}")
                time.sleep(30)
            time.sleep(20)

        # Define final summary prompt from prompt.py
        final_prompt = PromptTemplate.from_template(final_prompt_template)

        final_reduce_chain = LLMChain(llm=self.llm, prompt=final_prompt)
        final_summary_chain = StuffDocumentsChain(llm_chain=final_reduce_chain, document_variable_name="summaries")

        final_documents = [Document(page_content=summary) for summary in summaries]
        final_result = final_summary_chain.invoke({"input_documents": final_documents}, return_only_outputs=True)

        summary_text = final_result["output_text"]

        # Store summary for this url in chroma db
        store_in_chroma({repo_url: summary_text})
        # display_summaries()

        return summary_text
