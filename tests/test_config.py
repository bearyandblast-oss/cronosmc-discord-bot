import pytest

from src.config import load_settings


def test_load_settings_requires_token(monkeypatch) -> None:
    monkeypatch.delenv("DISCORD_TOKEN", raising=False)
    with pytest.raises(RuntimeError, match="DISCORD_TOKEN"):
        load_settings()


def test_load_settings_reads_optional_ids(monkeypatch) -> None:
    monkeypatch.setenv("DISCORD_TOKEN", "test-token")
    monkeypatch.setenv("GUILD_ID", "123")
    monkeypatch.setenv("STAFF_APPLICATION_CHANNEL_ID", "456")
    monkeypatch.setenv("TICKET_CHANNEL_ID", "789")

    settings = load_settings()

    assert settings.token == "test-token"
    assert settings.guild_id == 123
    assert settings.application_channel_id == 456
    assert settings.ticket_channel_id == 789
