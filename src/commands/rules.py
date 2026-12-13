import discord
from discord import app_commands

from src.i18n import RULES


@app_commands.command(name="rules", description="Mostra il regolamento di CronosMC")
@app_commands.describe(language="Lingua della risposta")
@app_commands.choices(language=[
    app_commands.Choice(name="Italiano", value="it"),
    app_commands.Choice(name="English", value="en"),
])
async def rules(interaction: discord.Interaction, language: str = "it") -> None:
    await interaction.response.send_message(RULES[language], ephemeral=True)
