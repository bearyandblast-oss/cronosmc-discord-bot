import discord
from discord import app_commands


@app_commands.command(name="ping", description="Controlla la latenza del bot")
async def ping(interaction: discord.Interaction) -> None:
    await interaction.response.send_message(
        f"Pong! `{round(interaction.client.latency * 1000)} ms`",
        ephemeral=True,
    )
