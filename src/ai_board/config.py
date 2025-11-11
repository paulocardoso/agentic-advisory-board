from pydantic_settings import BaseSettings
from pydantic import Field
from pathlib import Path


class Settings(BaseSettings):
    openai_api_key: str | None = Field(default=None, alias="OPENAI_API_KEY")
    vector_dir: str = Field(default=".vectorstore")


class Config:
    env_file = ".env"


settings = Settings() # Load on import
Path(settings.vector_dir).mkdir(parents=True, exist_ok=True)