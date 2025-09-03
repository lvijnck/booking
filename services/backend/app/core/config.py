from pydantic_settings import BaseSettings


class Settings(BaseSettings):   
    VERSION: str = "0.0.1"
    DATABASE_URL: str = "localhost:5432"

settings = Settings()