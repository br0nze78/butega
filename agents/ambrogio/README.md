# Ambrogio – BD / opportunities

Ambrogio scans the sources I choose, scores each opportunity against my criteria and sends me only those above a threshold, with the reasons for and against. On request it prepares a tailored CV and a first message as drafts. It never sends anything.

## Phase 1

Sources: two Telegram groups, read-only with my account.

Flow:

1. Vercel Cron (daily) → `/cron/ambrogio/daily` creates one task per source chat
2. Read new messages since the last one seen (`source_state`)
3. Drop chatter and messages without an offer
4. Score the rest (0–100) with structured output; the code applies weights and threshold
5. Above threshold → Telegram notification with [Interested] [Prepare CV and message] [Discard]

The full spec (criteria, weights, permissions, open questions) lives in Notion.
