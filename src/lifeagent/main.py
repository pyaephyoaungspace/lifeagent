import logging

from groq import Groq
from pydantic import ValidationError

from .agent.base import ChatError, Conversation
from .agent.groq_client import GroqProvider
from .core.config import Settings
from .core.logging import configure_logging

logger = logging.getLogger(__name__)


def chat(session: Conversation, name: str) -> None:
    print(f"{name} | Groq | /clear resets chat · /exit quits")
    while True:
        text = input("You: ").strip()
        if not text:
            continue
        if text.lower() in {"/exit", "exit", "quit"}:
            return
        if text.lower() == "/clear":
            session.history.clear()
            print("Session history cleared.")
            continue
        try:
            print(f"{name}: {session.send(text)}")
        except ChatError as exc:
            logger.warning("%s", exc)


def main() -> int:
    configure_logging()
    try:
        settings = Settings()
    except ValidationError as exc:
        fields = ", ".join(str(e["loc"][0]).upper() for e in exc.errors())
        logger.error("Check %s in .env (see .env.example).", fields)
        return 1

    try:
        with Groq(
            api_key=settings.groq_api_key.get_secret_value(), timeout=30, max_retries=0
        ) as client:
            provider = GroqProvider(client, settings.groq_model)
            chat(Conversation(provider), settings.app_name)
    except (KeyboardInterrupt, EOFError):
        print()
    return 0
