import discord

from src.commands.media import media
from src.commands.report import report
from src.commands.staff import staff
from src.commands.support import support
from src.ticket_panel import (
    REQUEST_COPY,
    OpenRequestButton,
    RequestPanelView,
    meets_media_audience,
    meets_staff_age,
    request_embed,
)


def test_request_categories_are_separate_slash_commands() -> None:
    assert {staff.name, media.name, support.name, report.name} == {
        "staff",
        "media",
        "support",
        "report",
    }


def test_request_cards_have_brand_color_and_category_requirements() -> None:
    embed = request_embed("staff", "it")
    assert embed.color == discord.Color.orange()
    assert embed.title == "✦  CANDIDATURA STAFF"
    assert "13 anni" in embed.fields[0].value
    assert "50 iscritti o follower" in request_embed("media", "it").fields[0].value


def test_each_request_has_its_own_persistent_button_in_both_languages() -> None:
    for language in ("it", "en"):
        for category in ("staff", "media", "support", "report"):
            view = RequestPanelView(category, language)
            button = next(
                child for child in view.children
                if isinstance(child, OpenRequestButton)
            )
            assert view.timeout is None
            assert button.custom_id == f"cronosmc:open:{category}:{language}"
            assert button.label == REQUEST_COPY[language][category]["button"]


def test_application_requirements_are_enforced_at_the_threshold() -> None:
    assert not meets_staff_age("12")
    assert meets_staff_age("13")
    assert not meets_staff_age("unknown")
    assert not meets_media_audience("49")
    assert meets_media_audience("50")
    assert not meets_media_audience("unknown")
