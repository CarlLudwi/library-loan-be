from pydantic import BaseModel
import os

class Settings(BaseModel):
  database_url: str = os.getenv("DATABASE_URL", "postgresql+psycopg2://postgres:postgres@localhost:5432/library")
  cors_origins: str = os.getenv("CORS_ORIGINS", "http://localhost:5173")
  app_env: str = os.getenv("APP_ENV", "dev")

settings = Settings()
