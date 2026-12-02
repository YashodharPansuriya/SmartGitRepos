import chromadb


def initialize_chroma_client():
    client = chromadb.PersistentClient(path="db/git_summary_data")
    return client


# Function to store repository contents in Chroma DB
def store_in_chroma(repo_contents):
    client = initialize_chroma_client()
    collection = client.get_or_create_collection(name='github_files')
    existing_ids = collection.get()['ids']
    for repo_url, combined_content in repo_contents.items():
        if repo_url not in existing_ids:
            collection.add(ids=[repo_url], documents=[combined_content])
        else:
            print(f"Repository {repo_url} is already in ChromaDB, skipping.")


# Function to retrieve repository contents from Chroma DB
def retrieve_from_chroma():
    client = initialize_chroma_client()
    collection = client.get_or_create_collection(name='github_files')
    results = collection.get()
    return {repo_url: summary for repo_url, summary in zip(results['ids'], results['documents'])}


# Function to display retrieved summaries
def display_summaries():
    summaries = retrieve_from_chroma()
    for repo_url, summary in summaries.items():
        print(f"Repository Store in Chroma URL: {repo_url}\nSummary:\n{summary}\n")
