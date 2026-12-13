import discord
from discord import app_commands

from src.commands.common import show_request


@app_commands.command(name="report", description="Segnala un giocatore allo staff")
async def report(interaction: discord.Interaction) -> None:
    await show_request(interaction, "report")
