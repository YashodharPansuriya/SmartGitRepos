import gen_ai_hub.proxy
from gen_ai_hub.proxy import set_proxy_version
from gen_ai_hub.proxy.langchain import init_llm, init_embedding_model
from pathlib import Path
PROJECT_ROOT_DIR = Path(__file__).parent.parent

from config import (
    LLM_COMMONS_PROXY,
    AICORE_API_BASE,
    AICORE_AUTH_URL,
    AICORE_CLIENT_ID,
    AICORE_CLIENT_SECRET,
    AICORE_RESOURCE_GROUP,
)

set_proxy_version(LLM_COMMONS_PROXY)
gen_ai_hub.proxy.api_base = AICORE_API_BASE
gen_ai_hub.proxy.auth_url = AICORE_AUTH_URL
gen_ai_hub.proxy.client_id = AICORE_CLIENT_ID
gen_ai_hub.proxy.client_secret = AICORE_CLIENT_SECRET
gen_ai_hub.proxy.resource_group = AICORE_RESOURCE_GROUP

# LLM Models
LLM_Models = [
    "gpt-35-turbo",
    "gpt-4",
    "gpt-4-32k",
]

# Embedding Models
Embedding_Models = [
    "text-embedding-ada-002",
    "amazon-titan-e1t-medium",
    "gcp-textembedding-gecko-001",
]


class llmModels:
    def __init__(self, llm_id: str, temperature: float, max_tokens: int):
        self.llm_id = llm_id
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.llm = self._initialize_llm()

    def _initialize_llm(self):
        return init_llm(self.llm_id, temperature=self.temperature, max_tokens=self.max_tokens)


class EmbeddingModels:
    def __init__(self, model_id: str):
        self.model_id = model_id
        self.embedding = self._initialize_embedding()

    def _initialize_embedding(self):
        return init_embedding_model(self.model_id)


# Call Embedding Models
EMBEDDING = EmbeddingModels(model_id=Embedding_Models[0])

# Call LLM Models
LLM = llmModels(llm_id=LLM_Models[2], temperature=0.0, max_tokens=5000)