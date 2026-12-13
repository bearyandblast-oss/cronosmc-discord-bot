import discord
from discord import app_commands

from src.ticket_panel import TicketPanelView, ticket_panel_embed


@app_commands.command(
    name="pannello",
    description="Pubblica il pannello ticket in questo canale",
)
@app_commands.guild_only()
@app_commands.default_permissions(manage_guild=True)
@app_commands.checks.has_permissions(manage_guild=True)
@app_commands.describe(language="Lingua del pannello")
@app_commands.choices(language=[
    app_commands.Choice(name="Italiano", value="it"),
    app_commands.Choice(name="English", value="en"),
])
async def panel(interaction: discord.Interaction, language: str = "it") -> None:
    await interaction.response.send_message(
        embed=ticket_panel_embed(language),
        view=TicketPanelView(language),
    )
