import os

from pydantic import BaseModel


class Settings(BaseModel):
    api_key: str = os.getenv("API_KEY")
    database_url: str = os.getenv("DATABASE_URL")
    migrate_on_start: bool = os.getenv("MIGRATE_ON_START", "false").lower() == "true"
    max_activity_depth: int = os.getenv("MAX_ACTIVITY_DEPTH")


settings = Settings()
