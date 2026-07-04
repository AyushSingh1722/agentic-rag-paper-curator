import os
from pathlib import Path
from typing import Literal, Optional

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_FILE_PATH = PROJECT_ROOT / ".env"


class BaseConfigSettings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_nested_delimiter="__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )


class HFSourceSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="HF_SOURCE__",
        env_nested_delimiter="__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    base_url: str = "https://huggingface.co"
    daily_papers_path_template: str = "/papers/date/{date}"
    request_timeout_seconds: int = 30
    max_retries: int = 3
    retry_delay_seconds: float = 2.0
    rate_limit_delay_seconds: float = 1.0
    scrape_comments: bool = False
    persist_raw_responses: bool = False
    user_agent: str = "hf-paper-curator/0.1.0"


class PostgresSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="HF_POSTGRES__",
        env_nested_delimiter="__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    database_url: str = "postgresql://user:password@localhost:5432/rag_db"
    echo_sql: bool = False
    pool_size: int = 20
    max_overflow: int = 0


class OpenSearchSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="HF_OPENSEARCH__",
        env_nested_delimiter="__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    host: str = "http://localhost:9200"
    paper_index_name: str = "hf-papers"
    chunk_index_name: str = "hf-paper-chunks"
    vector_dimension: int = 1024
    vector_space_type: str = "cosinesimil"
    use_ssl: bool = False
    verify_certs: bool = False


class ChunkingSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="HF_CHUNKING__",
        env_nested_delimiter="__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    chunk_size: int = 400
    overlap_size: int = 80
    min_chunk_size: int = 80


class OllamaSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="HF_OLLAMA__",
        env_nested_delimiter="__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    host: str = "http://localhost:11434"
    analysis_model: str = "llama3.2:3b"
    synthesis_model: str = "llama3.1:8b"
    timeout_seconds: int = 300


class PremiumModelSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="HF_PREMIUM_MODEL__",
        env_nested_delimiter="__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    provider: Optional[Literal["azure_openai", "openai", "anthropic"]] = None
    endpoint: str = ""
    api_key: str = ""
    api_version: str = ""
    deployment_name: str = ""


class LangfuseSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="HF_LANGFUSE__",
        env_nested_delimiter="__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    enabled: bool = False
    host: str = "http://localhost:3000"
    public_key: str = ""
    secret_key: str = ""
    debug: bool = False


class TelegramSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="HF_TELEGRAM__",
        env_nested_delimiter="__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    enabled: bool = False
    bot_token: str = ""
    run_in_api: bool = False


class DataPathsSettings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="HF_PATHS__",
        env_nested_delimiter="__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    data_root: str = "./data/hf_paper_curator"
    raw_dir: str = "./data/hf_paper_curator/raw"
    cache_dir: str = "./data/hf_paper_curator/cache"
    reports_dir: str = "./data/hf_paper_curator/reports"

    @field_validator("data_root", "raw_dir", "cache_dir", "reports_dir")
    @classmethod
    def ensure_directory(cls, value: str) -> str:
        os.makedirs(value, exist_ok=True)
        return value


class Settings(BaseConfigSettings):
    model_config = SettingsConfigDict(
        env_file=[".env", str(ENV_FILE_PATH)],
        env_prefix="HF__",
        env_nested_delimiter="__",
        extra="ignore",
        frozen=True,
        case_sensitive=False,
    )

    app_version: str = "0.1.0"
    debug: bool = True
    environment: Literal["development", "staging", "production"] = "development"
    service_name: str = "hf-paper-curator-api"

    default_model_provider: Literal["ollama", "premium"] = "ollama"
    enable_tracing: bool = False
    enable_telegram: bool = False

    source: HFSourceSettings = Field(default_factory=HFSourceSettings)
    postgres: PostgresSettings = Field(default_factory=PostgresSettings)
    opensearch: OpenSearchSettings = Field(default_factory=OpenSearchSettings)
    chunking: ChunkingSettings = Field(default_factory=ChunkingSettings)
    ollama: OllamaSettings = Field(default_factory=OllamaSettings)
    premium_model: PremiumModelSettings = Field(default_factory=PremiumModelSettings)
    langfuse: LangfuseSettings = Field(default_factory=LangfuseSettings)
    telegram: TelegramSettings = Field(default_factory=TelegramSettings)
    paths: DataPathsSettings = Field(default_factory=DataPathsSettings)


def get_settings() -> Settings:
    return Settings()
