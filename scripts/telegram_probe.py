"""Local check: find the groups' ids and read a few recent messages.

    python scripts/telegram_probe.py                  # list groups matching the default names
    python scripts/telegram_probe.py "Hi!Founders"    # list groups matching a name

Put the ids (or @usernames) you want in TELEGRAM_SOURCE_CHATS.
Read-only: this script never sends anything.
"""

import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from telethon import TelegramClient  # noqa: E402
from telethon.sessions import StringSession  # noqa: E402

from core.config import get_settings  # noqa: E402

DEFAULT_NAMES = ["Programmatori", "Hi!Founders"]
PREVIEW_MESSAGES = 3


async def main(names: list[str]) -> None:
    s = get_settings()
    if not (s.telegram_api_id and s.telegram_api_hash and s.telegram_session):
        raise SystemExit("Run scripts/telegram_login.py and fill in .env first")

    async with TelegramClient(StringSession(s.telegram_session), s.telegram_api_id, s.telegram_api_hash) as client:
        async for dialog in client.iter_dialogs():
            if not dialog.is_group and not dialog.is_channel:
                continue
            if not any(n.lower() in (dialog.name or "").lower() for n in names):
                continue
            username = getattr(dialog.entity, "username", None)
            print(f"\n{dialog.name}  id={dialog.id}  username={'@' + username if username else '-'}")
            async for msg in client.iter_messages(dialog.entity, limit=PREVIEW_MESSAGES):
                text = (msg.message or "").replace("\n", " ")[:120]
                print(f"  [{msg.date:%Y-%m-%d %H:%M}] {text}")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:] or DEFAULT_NAMES))
