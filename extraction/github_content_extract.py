import requests
from tenacity import retry, stop_after_attempt, wait_fixed, retry_if_exception_type


def fetch_github_repo_contents(repo_url, github_api_token):
    parts = repo_url.strip("/").split("/")
    owner = parts[-2]
    repo = parts[-1]
    headers = {"Authorization": f"token {github_api_token}"}

    @retry(retry=retry_if_exception_type(requests.exceptions.RequestException), stop=stop_after_attempt(5),
           wait=wait_fixed(60))
    def get_contents(api_url):
        response = requests.get(api_url, headers=headers)
        response.raise_for_status()
        return response.json()

    def fetch_files(api_url):
        contents = get_contents(api_url)
        if contents is None:
            return {}
        files_dict = {}
        for item in contents:
            if item['type'] == 'file' and 'download_url' in item:
                file_name = item['path']
                download_url = item['download_url']
                try:
                    file_response = requests.get(download_url, headers=headers)
                    file_response.raise_for_status()
                    files_dict[file_name] = file_response.text
                except requests.exceptions.RequestException as e:
                    print(f"Error fetching file: {file_name}. Error: {e}")
            elif item['type'] == 'dir':
                dir_url = item['url']
                files_dict.update(fetch_files(dir_url))
        return files_dict

    api_url = f"https://api.github.com/repos/{owner}/{repo}/contents"
    return fetch_files(api_url)
