"""Settings loaded from environment variables (.env locally, Vercel env in production)."""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    telegram_api_id: int | None = None
    telegram_api_hash: str | None = None
    telegram_session: str | None = Field(default=None, repr=False)
    telegram_source_chats: str = ""

    telegram_bot_token: str | None = Field(default=None, repr=False)
    telegram_owner_chat_id: str | None = None

    anthropic_api_key: str | None = Field(default=None, repr=False)

    supabase_url: str | None = None
    supabase_service_key: str | None = Field(default=None, repr=False)

    notion_token: str | None = Field(default=None, repr=False)

    cron_secret: str | None = Field(default=None, repr=False)

    @property
    def source_chats(self) -> list[str | int]:
        """Chats Ambrogio may read: numeric ids become int, the rest stay as usernames."""
        chats: list[str | int] = []
        for raw in self.telegram_source_chats.split(","):
            item = raw.strip()
            if not item:
                continue
            chats.append(int(item) if item.lstrip("-").isdigit() else item)
        return chats


@lru_cache
def get_settings() -> Settings:
    return Settings()
