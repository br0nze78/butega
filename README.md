# Butéga

*La butéga* — Milanese for "the workshop". A small team of AI agents, written by hand, that support my work as Fractional CPO/CTO.

Agents find, evaluate and prepare. **I decide and approve.** Nothing leaves the system (emails, messages, posts, applications) without my explicit OK on Telegram.

## Agents

| Agent | Role | Status |
| --- | --- | --- |
| **Ambrogio** | BD / opportunities: scans sources, scores fit, proposes only what is worth my time | Phase 1 – in progress |
| Content | LinkedIn content for positioning | Phase 2 |
| Product | Acceptance criteria and tickets on Linear | Phase 2 |
| Dev | Pull request review | Phase 2 |
| Chief of Staff | Weekly plan against OKRs | Phase 2 |

## How it works

```
trigger (Vercel Cron / Telegram / another agent)
  → task in the queue (Postgres / Supabase)
  → FastAPI function on Vercel runs the agent (LLM + tools)
  → result as a draft → Telegram: [Approve] [Edit] [Discard]
  → action only after approval
```

## Repository layout

```
core/           task queue, approvals, memory, budget
integrations/   telegram_reader (Telethon), notion, gmail, supabase
agents/         one folder per agent (prompt, criteria, scoring)
api/            FastAPI endpoints: cron, webhooks, Telegram bot
scripts/        local tools (e.g. Telegram session generation)
tests/
vercel.json     cron jobs and routing
```

Rule: an agent depends on `core` and `integrations`, never on another agent. Agents talk to each other by creating tasks.

## Getting started

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # fill in the values, never commit .env
python scripts/telegram_login.py   # one-time: generates TELEGRAM_SESSION
python scripts/telegram_probe.py   # lists your groups and reads a few messages
uvicorn api.index:app --reload
```

## Secrets

This repository is public. Secrets live only in `.env` (local, git-ignored) and in Vercel environment variables:

- `TELEGRAM_SESSION` gives **full access** to the Telegram account. Never log it, never commit it. If in doubt, terminate the session from Telegram → Settings → Devices and generate a new one.
- Personal profile, sources and fit criteria live in Notion, not in this repo.
