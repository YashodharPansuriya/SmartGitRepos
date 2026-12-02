import os
from dotenv import load_dotenv

load_dotenv()

LLM_COMMONS_PROXY: str = os.environ["LLM_COMMONS_PROXY"]
AICORE_CLIENT_ID: str = os.environ["AICORE_CLIENT_ID"]
AICORE_CLIENT_SECRET: str = os.environ["AICORE_CLIENT_SECRET"]
AICORE_AUTH_URL: str = os.environ["AICORE_AUTH_URL"]
AICORE_API_BASE: str = os.environ["AICORE_API_BASE"]
AICORE_RESOURCE_GROUP: str = os.environ["AICORE_RESOURCE_GROUP"]
AICORE_BASE_URL: str = os.environ["AICORE_BASE_URL"]
GITHUB_ACCESS_TOKEN: str = os.environ["GITHUB_ACCESS_TOKEN"]
