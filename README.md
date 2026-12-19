# LifeAgent

A terminal assistant for planning daily activities with Groq. Run from the
`lifeagent` directory in WSL using Python 3.13 and uv.

1. Run `uv sync --locked`.
2. If `.env` does not exist, run `cp -n .env.example .env`. Set `GROQ_API_KEY`
   in `.env` using a key from https://console.groq.com/keys. Choose a
   `GROQ_MODEL` available to your account. Keep `.env` private.
3. Run `uv run lifeagent`. Try “Plan a 30-minute Python study session.”

Each message sends your prompt and up to ten previous exchanges to Groq.
History is held in memory only. Type `/clear` to forget the conversation
locally or `/exit` to quit. This version offers advice; it cannot schedule
reminders or save tasks yet.

## Offline checks

```sh
uv run pytest -q
uv run ruff check .
uv run ruff format --check .
```

Tests simulate Groq responses and do not need a real API key.
