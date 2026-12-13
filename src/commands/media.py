import discord
from discord import app_commands

from src.commands.common import show_request


@app_commands.command(name="media", description="Apri la candidatura creator o media")
async def media(interaction: discord.Interaction) -> None:
    await show_request(interaction, "media")
