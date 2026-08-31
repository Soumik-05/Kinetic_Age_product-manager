import os
from pydantic import BaseModel

class Settings(BaseModel):
    PROJECT_NAME: str = "ApexMock AI - Agentic AI Avatar Interview Coach"
    VERSION: str = "1.0.0"
    API_PREFIX: str = "/api"
    BASE_DIR: str = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_DIR: str = os.path.join(BASE_DIR, "data")
    DATABASE_PATH: str = os.path.join(DATA_DIR, "sessions.db")
    MAX_QUESTIONS_PER_SESSION: int = 3

settings = Settings()
os.makedirs(settings.DATA_DIR, exist_ok=True)
