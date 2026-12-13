import discord
from discord import app_commands

from src.embeds import branded_embed


@app_commands.command(name="ping", description="Controlla la latenza del bot")
async def ping(interaction: discord.Interaction) -> None:
    latency = round(interaction.client.latency * 1000)
    language = "it" if interaction.locale.value.startswith("it") else "en"
    embed = branded_embed(
        "TUTTO SOTTO CONTROLLO" if language == "it"
        else "ALL SYSTEMS OPERATIONAL",
        f"**{latency} ms**  •  Latenza gateway" if language == "it"
        else f"**{latency} ms**  •  Gateway latency",
        language=language,
        footer="CRONOSMC  •  STATO DEL BOT" if language == "it"
        else "CRONOSMC  •  BOT STATUS",
    )
    await interaction.response.send_message(
        embed=embed,
        ephemeral=True,
    )
