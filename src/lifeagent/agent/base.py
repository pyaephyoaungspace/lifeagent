from typing import Protocol


class ChatError(Exception):
    """A message safe to display when a chat request fails."""


class ChatProvider(Protocol):
    def reply(self, history: list[tuple[str, str]], text: str) -> str: ...


class Conversation:
    def __init__(self, provider: ChatProvider):
        self.provider = provider
        self.history: list[tuple[str, str]] = []

    def send(self, text: str) -> str:
        answer = self.provider.reply(self.history, text)
        self.history.append((text, answer))
        self.history = self.history[-10:]
        return answer
