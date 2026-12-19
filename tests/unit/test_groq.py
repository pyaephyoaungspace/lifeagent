import json

import httpx
import pytest
from groq import Groq

from lifeagent.agent.base import ChatError, Conversation
from lifeagent.agent.groq_client import GroqProvider
from lifeagent.main import chat


def test_session_recovery_and_clear(monkeypatch, capsys):
    requests = []

    def respond(request):
        messages = json.loads(request.content)["messages"]
        requests.append([m["content"] for m in messages[1:]])
        if len(requests) == 2:
            return httpx.Response(429, json={"error": {"message": "quota"}})
        return httpx.Response(
            200, json={"choices": [{"message": {"role": "assistant", "content": "OK"}}]}
        )

    inputs = iter(["first", "failed", "retry", "/clear", "fresh", "/exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    with Groq(
        api_key="test",
        max_retries=0,
        http_client=httpx.Client(transport=httpx.MockTransport(respond)),
    ) as client:
        chat(Conversation(GroqProvider(client, "test")), "LifeAgent")
    assert requests == [
        ["first"],
        ["first", "OK", "failed"],
        ["first", "OK", "retry"],
        ["fresh"],
    ]
    assert capsys.readouterr().out.count("LifeAgent: OK") == 3


def test_auth_failure_hides_provider_details():
    transport = httpx.MockTransport(
        lambda _: httpx.Response(401, json={"error": {"message": "private-test-value"}})
    )
    with (
        Groq(api_key="test", http_client=httpx.Client(transport=transport)) as client,
        pytest.raises(ChatError, match="GROQ_API_KEY") as caught,
    ):
        GroqProvider(client, "test").reply([], "hello")
    assert "private-test-value" not in str(caught.value)
