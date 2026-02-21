from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

    bot_token: str = Field(alias="BOT_TOKEN")

    app_env: str = Field(default="dev", alias="APP_ENV")

    # Из строки "1,2,3" получим список
    admin_ids: List[int] = Field(default_factory=list, alias="ADMIN_IDS")

    sqlite_path: str = Field(default="./data/bot.db", alias="SQLITE_PATH")

    history_limit: int = Field(default=50, alias="HISTORY_LIMIT")

    rate_limit_window_seconds: int = Field(default=10, alias="RATE_LIMIT_WINDOW_SECONDS")
    rate_limit_max_messages: int = Field(default=5, alias="RATE_LIMIT_MAX_MESSAGES")


settings = Settings()