"""One-time local login that prints a Telethon StringSession.

Run on your own machine, never on a server:
    python scripts/telegram_login.py

Telegram sends a login code to your app. Copy the printed session into
.env (TELEGRAM_SESSION) and into Vercel's environment variables.
Treat it like a password: it gives full access to the account.
"""

import asyncio
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from telethon import TelegramClient  # noqa: E402
from telethon.sessions import StringSession  # noqa: E402

from core.config import get_settings  # noqa: E402


async def main() -> None:
    settings = get_settings()
    if not (settings.telegram_api_id and settings.telegram_api_hash):
        raise SystemExit("Set TELEGRAM_API_ID and TELEGRAM_API_HASH in .env first")

    async with TelegramClient(StringSession(), settings.telegram_api_id, settings.telegram_api_hash) as client:
        me = await client.get_me()
        print(f"\nLogged in as {me.first_name} (@{me.username})")
        print("\nTELEGRAM_SESSION (keep it secret):\n")
        print(client.session.save())


if __name__ == "__main__":
    asyncio.run(main())
