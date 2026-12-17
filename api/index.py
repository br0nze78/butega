"""FastAPI entry point (Vercel Python runtime picks up `app`)."""

from fastapi import Depends, FastAPI, Header, HTTPException

from agents.ambrogio import AGENT_NAME
from core.config import Settings, get_settings
from core.tasks import Task, TaskTrigger

app = FastAPI(title="Butéga")


def require_cron_secret(
    authorization: str | None = Header(default=None),
    settings: Settings = Depends(get_settings),
) -> None:
    if not settings.cron_secret or authorization != f"Bearer {settings.cron_secret}":
        raise HTTPException(status_code=401, detail="unauthorized")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/cron/ambrogio/daily", dependencies=[Depends(require_cron_secret)])
def ambrogio_daily(settings: Settings = Depends(get_settings)) -> dict[str, object]:
    """Create one scan task per source chat. Running them comes next."""
    tasks = [
        Task(agent=AGENT_NAME, kind="scan_telegram_chat", trigger=TaskTrigger.CRON, input={"chat": chat})
        for chat in settings.source_chats
    ]
    # TODO: persist tasks in Supabase and dispatch them
    return {"created": len(tasks), "chats": [t.input["chat"] for t in tasks]}
