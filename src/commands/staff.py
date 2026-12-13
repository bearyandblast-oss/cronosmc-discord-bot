import discord
from discord import app_commands

from src.commands.common import show_request


@app_commands.command(name="staff", description="Apri la candidatura per entrare nello staff")
async def staff(interaction: discord.Interaction) -> None:
    await show_request(interaction, "staff")
