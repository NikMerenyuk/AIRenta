import os
from pathlib import Path

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Конфигурация бота"""

    BOT_TOKEN: str
    FASTAPI_BASE_URL: str

    class Config:
        env_file = str(Path(__file__).parent.parent.parent / '.env')
        env_file_encoding = 'utf-8'


settings = Settings()

BOT_TOKEN = settings.BOT_TOKEN
FASTAPI_BASE_URL = settings.FASTAPI_BASE_URL
