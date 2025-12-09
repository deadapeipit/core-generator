# config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    host: str = "0.0.0.0"
    port: int = 8000
    debug: bool = False
    default_question_count: int = 5
    max_question_count: int = 100
    log_level: str = "INFO"

    class Config:
        env_file = ".env"

settings = Settings()