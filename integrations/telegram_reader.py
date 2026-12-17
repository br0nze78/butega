"""Read-only access to Telegram groups through the client API (Telethon).

The session gives full access to the account, so this module deliberately
exposes only reading, and only from the chats listed in TELEGRAM_SOURCE_CHATS.
"""

from collections.abc import AsyncIterator
from dataclasses import dataclass
from datetime import datetime

from telethon import TelegramClient
from telethon.sessions import StringSession

from core.config import Settings


@dataclass(frozen=True)
class GroupMessage:
    chat_id: int
    chat_title: str
    message_id: int
    date: datetime
    sender: str | None
    text: str
    link: str | None


class TelegramReader:
    def __init__(self, settings: Settings) -> None:
        if not (settings.telegram_api_id and settings.telegram_api_hash and settings.telegram_session):
            raise RuntimeError("Telegram client settings are missing")
        self._allowed = settings.source_chats
        self._client = TelegramClient(
            StringSession(settings.telegram_session),
            settings.telegram_api_id,
            settings.telegram_api_hash,
        )

    async def __aenter__(self) -> "TelegramReader":
        await self._client.connect()
        if not await self._client.is_user_authorized():
            raise RuntimeError("Telegram session is not authorized: run scripts/telegram_login.py")
        return self

    async def __aexit__(self, *exc: object) -> None:
        await self._client.disconnect()

    async def new_messages(self, chat: str | int, after_id: int = 0, limit: int = 200) -> AsyncIterator[GroupMessage]:
        """Yield text messages newer than after_id, oldest first, from an allowed chat."""
        if chat not in self._allowed:
            raise PermissionError(f"Chat {chat!r} is not in TELEGRAM_SOURCE_CHATS")

        entity = await self._client.get_entity(chat)
        title = getattr(entity, "title", str(chat))
        username = getattr(entity, "username", None)

        async for msg in self._client.iter_messages(entity, min_id=after_id, limit=limit, reverse=True):
            if not msg.message:
                continue
            sender = await msg.get_sender()
            yield GroupMessage(
                chat_id=msg.chat_id,
                chat_title=title,
                message_id=msg.id,
                date=msg.date,
                sender=getattr(sender, "username", None) or getattr(sender, "first_name", None),
                text=msg.message,
                link=f"https://t.me/{username}/{msg.id}" if username else None,
            )
