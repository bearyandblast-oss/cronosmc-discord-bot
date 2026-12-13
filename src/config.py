import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    token: str
    guild_id: int | None
    application_channel_id: int | None
    ticket_channel_id: int | None


def optional_int(name: str) -> int | None:
    value = os.getenv(name)
    if not value:
        return None
    return int(value)


def load_settings(token: str | None = None) -> Settings:
    resolved_token = token or os.getenv("DISCORD_TOKEN")
    if not resolved_token:
        raise RuntimeError("DISCORD_TOKEN is required")

    return Settings(
        token=resolved_token,
        guild_id=optional_int("GUILD_ID"),
        application_channel_id=optional_int("STAFF_APPLICATION_CHANNEL_ID"),
        ticket_channel_id=optional_int("TICKET_CHANNEL_ID"),
    )
