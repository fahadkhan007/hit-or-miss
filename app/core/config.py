from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config=SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    
    QDRANT_API_KEY: str
    QDRANT_ENDPOINT: str
    
    DATABASE_URL: str
    
    GROQ_API_KEY: str
    GROQ_MODEL: str = "openai/gpt-oss-20b"
    OPENAI_BASE_URL: str
    
    SIMILARITY_THREASHOLD_SCORE: float
    USE_EXACT_CACHE: bool = True
    
    
    
    
settings = Settings()  # type: ignore