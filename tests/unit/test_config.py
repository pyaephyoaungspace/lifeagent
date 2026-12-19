import pytest
from pydantic import ValidationError

from lifeagent.core.config import Settings


def test_missing_key(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    with pytest.raises(ValidationError, match="groq_api_key"):
        Settings()


def test_dotenv_key_is_masked(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    (tmp_path / ".env").write_text("GROQ_API_KEY=private-test-value\n")
    settings = Settings()
    assert settings.groq_api_key.get_secret_value() == "private-test-value"
    assert "private-test-value" not in repr(settings)
