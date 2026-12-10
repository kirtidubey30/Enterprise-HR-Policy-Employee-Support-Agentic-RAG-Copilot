from importlib import import_module
from functools import lru_cache
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
try:
    _settings = import_module("pydantic_settings")
    BaseSettings = _settings.BaseSettings
    SettingsConfigDict = _settings.SettingsConfigDict

except ModuleNotFoundError:
    from pydantic import BaseModel, ConfigDict

    BaseSettings = BaseModel
    SettingsConfigDict = ConfigDict


class Settings(BaseSettings):
    """
    Settings class for application configuration.
    """
    # Define your settings attributes here
    app_name: str = "Enterprise HR Policy Employee Support Agentic RAG Copilot"
    app_env: str = "development"
    openai_api_key: str = ""
    tavily_api_key: str = ""
    pinecone_api_key: str = ""
    pinecone_index_name: str = "fde-hr-policy-rag"
    pinecone_namespace: str = "comapany-hr-kb"
    embedding_model: str = "text-embedding-3-small"
    openai_model: str = "gpt-4o-mini"
    top_k: int = 4
    max_retries: int = 1
    admin_api_key: str = "change-me-in-production"
    audit_db_path: str = str(BASE_DIR / "data" / "audit.db")
    upload_dir: str = str(BASE_DIR / "data" / "uploads")
    sample_kb_dir: str = str(BASE_DIR / "data" / "sample_kb")
    model_config = SettingsConfigDict(env_file=str(BASE_DIR / ".env"), extra="ignore")

    
@lru_cache()
def get_settings() -> Settings:
    return Settings()