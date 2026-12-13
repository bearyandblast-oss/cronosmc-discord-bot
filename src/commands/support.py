import discord
from discord import app_commands

from src.commands.common import show_request


@app_commands.command(name="support", description="Apri una richiesta di supporto")
async def support(interaction: discord.Interaction) -> None:
    await show_request(interaction, "support")
