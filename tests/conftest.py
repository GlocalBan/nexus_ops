import pytest


@pytest.fixture
def settings_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", "sqlite:///stage1-test.db")
    monkeypatch.setenv("LLM_API_KEY", "dummy-test-key")
    monkeypatch.setenv("MAX_RETRIES", "3")
