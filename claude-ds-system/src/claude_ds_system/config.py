from __future__ import annotations

from functools import lru_cache
from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    anthropic_api_key: str | None = Field(default=None, alias="ANTHROPIC_API_KEY")
    claude_model: str = Field(default="claude-sonnet-4-5", alias="CLAUDE_MODEL")
    use_vertex_claude: bool = Field(default=False, alias="USE_VERTEX_CLAUDE")
    gcp_project_id: str | None = Field(default=None, alias="GCP_PROJECT_ID")
    gcp_region: str = Field(default="global", alias="GCP_REGION")
    bq_project_id: str | None = Field(default=None, alias="BQ_PROJECT_ID")
    bq_dataset: str | None = Field(default=None, alias="BQ_DATASET")
    bq_events_table: str = Field(default="session_events", alias="BQ_EVENTS_TABLE")
    bq_products_table: str = Field(default="products", alias="BQ_PRODUCTS_TABLE")
    neo4j_uri: str | None = Field(default=None, alias="NEO4J_URI")
    neo4j_user: str | None = Field(default=None, alias="NEO4J_USER")
    neo4j_password: str | None = Field(default=None, alias="NEO4J_PASSWORD")
    vertex_index_endpoint: str | None = Field(default=None, alias="VERTEX_INDEX_ENDPOINT")
    vertex_deployed_index_id: str | None = Field(default=None, alias="VERTEX_DEPLOYED_INDEX_ID")


@lru_cache
def get_settings() -> Settings:
    return Settings()
