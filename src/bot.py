import discord
from discord.ext import commands

from src.config import Settings, load_settings
from src.commands.media import media
from src.commands.panel import panel
from src.commands.ping import ping
from src.commands.report import report
from src.commands.rules import rules
from src.commands.staff import staff
from src.commands.support import support
from src.ticket_panel import RequestPanelView, TicketPanelView


class CronosMCBot(commands.Bot):
    def __init__(self, settings: Settings):
        intents = discord.Intents.default()
        super().__init__(command_prefix="!", intents=intents)
        self.settings = settings

    async def setup_hook(self) -> None:
        guild = (
            discord.Object(id=self.settings.guild_id)
            if self.settings.guild_id
            else None
        )
        for command in (rules, staff, media, support, report, ping, panel):
            self.tree.add_command(command, guild=guild)

        for language in ("it", "en"):
            for category in ("staff", "media", "support", "report"):
                self.add_view(RequestPanelView(category, language))
            self.add_view(TicketPanelView(language))

        await self.tree.sync(guild=guild)


def run(token: str | None = None) -> None:
    settings = load_settings(token)
    bot = CronosMCBot(settings)
    bot.run(settings.token)
