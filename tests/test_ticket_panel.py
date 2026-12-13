import discord

from src.commands.media import media
from src.commands.panel import panel
from src.commands.report import report
from src.commands.rules import rules_embed
from src.commands.staff import staff
from src.commands.support import support
from src.embeds import ORANGE, branded_embed
from src.ticket_panel import (
    REQUEST_COPY,
    OpenRequestButton,
    RequestPanelView,
    TicketCategorySelect,
    TicketPanelView,
    meets_media_audience,
    meets_staff_age,
    request_embed,
    ticket_panel_embed,
)


def test_branded_embed_uses_cronosmc_style() -> None:
    embed = branded_embed("LATENCY", "Pong!")
    assert embed.title == "✦  LATENCY"
    assert embed.description == "Pong!"
    assert embed.color == ORANGE
    assert embed.footer.text == "CRONOSMC  •  COMMUNITY UFFICIALE"


def test_rules_embed_formats_each_rule_as_a_separate_section() -> None:
    italian = rules_embed("it")
    english = rules_embed("en")
    assert italian.title == "✦  LE REGOLE DELLA COMMUNITY"
    assert english.title == "✦  COMMUNITY GUIDELINES"
    assert len(italian.fields) == len(english.fields) == 5
    assert italian.fields[0].name == "01  •  RISPETTO"
    assert "Respect all members" in english.fields[0].value


def test_request_categories_are_separate_slash_commands() -> None:
    assert {staff.name, media.name, support.name, report.name} == {
        "staff",
        "media",
        "support",
        "report",
    }


def test_pannello_posts_persistent_multicategory_ticket_panel() -> None:
    assert panel.name == "pannello"
    for language in ("it", "en"):
        view = TicketPanelView(language)
        assert view.timeout is None
        assert len(view.children) == 1
        selector = view.children[0]
        assert isinstance(selector, TicketCategorySelect)
        assert selector.custom_id == f"cronosmc:ticket-category:{language}"
        assert [option.value for option in selector.options] == [
            "support", "report", "staff", "media"
        ]
    assert "ticket privato" in ticket_panel_embed("it").description.lower()
    assert "menu" in ticket_panel_embed("it").description.lower()
    assert "menu" in ticket_panel_embed("en").description.lower()


def test_request_cards_have_brand_color_and_category_requirements() -> None:
    embed = request_embed("staff", "it")
    assert embed.color == ORANGE
    assert embed.title == "✦  🛡️  Candidatura Staff"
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
