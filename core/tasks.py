"""Task model shared by every agent.

Every trigger (cron, webhook, Telegram, another agent) creates a Task.
A worker runs it, the result becomes a draft, and nothing external happens
until I approve it.
"""

from datetime import datetime, timezone
from enum import StrEnum
from typing import Any
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class TaskStatus(StrEnum):
    PENDING = "pending"
    RUNNING = "running"
    AWAITING_APPROVAL = "awaiting_approval"
    DONE = "done"
    DISCARDED = "discarded"
    FAILED = "failed"


class TaskTrigger(StrEnum):
    CRON = "cron"
    WEBHOOK = "webhook"
    TELEGRAM = "telegram"
    AGENT = "agent"


class Task(BaseModel):
    id: UUID = Field(default_factory=uuid4)
    agent: str
    kind: str
    trigger: TaskTrigger
    input: dict[str, Any] = Field(default_factory=dict)
    status: TaskStatus = TaskStatus.PENDING
    output: dict[str, Any] | None = None
    error: str | None = None
    tokens_used: int = 0
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
