from fastapi.testclient import TestClient

from api.index import app
from core.config import Settings, get_settings


def settings_override() -> Settings:
    return Settings(_env_file=None, cron_secret="test-secret", telegram_source_chats="@group_a, -100123")


app.dependency_overrides[get_settings] = settings_override
client = TestClient(app)


def test_health() -> None:
    assert client.get("/health").json() == {"status": "ok"}


def test_cron_requires_secret() -> None:
    assert client.get("/cron/ambrogio/daily").status_code == 401


def test_cron_creates_one_task_per_chat() -> None:
    res = client.get("/cron/ambrogio/daily", headers={"Authorization": "Bearer test-secret"})
    assert res.status_code == 200
    assert res.json() == {"created": 2, "chats": ["@group_a", -100123]}
