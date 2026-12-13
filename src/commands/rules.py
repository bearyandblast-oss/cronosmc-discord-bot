import discord
from discord import app_commands

from src.embeds import branded_embed
from src.i18n import RULES

RULE_LABELS = {
    "it": ("RISPETTO", "FAIR PLAY", "NO SPAM", "USA I CANALI", "ASCOLTA LO STAFF"),
    "en": ("RESPECT", "FAIR PLAY", "NO SPAM", "USE CHANNELS", "FOLLOW STAFF"),
}


def rules_embed(language: str) -> discord.Embed:
    title = "LE REGOLE DELLA COMMUNITY" if language == "it" else "COMMUNITY GUIDELINES"
    rule_lines = RULES[language].split("\n", 1)[1].splitlines()
    embed = branded_embed(
        title,
        "Una community migliore parte da tutti noi." if language == "it"
        else "A better community starts with all of us.",
        language=language,
        footer="CRONOSMC  •  REGOLAMENTO" if language == "it"
        else "CRONOSMC  •  COMMUNITY GUIDELINES",
    )
    for index, line in enumerate(rule_lines, start=1):
        _, _, description = line.partition(". ")
        embed.add_field(
            name=f"{index:02}  •  {RULE_LABELS[language][index - 1]}",
            value=description,
            inline=False,
        )
    return embed


@app_commands.command(name="rules", description="Mostra il regolamento di CronosMC")
@app_commands.describe(language="Lingua della risposta")
@app_commands.choices(language=[
    app_commands.Choice(name="Italiano", value="it"),
    app_commands.Choice(name="English", value="en"),
])
async def rules(interaction: discord.Interaction, language: str = "it") -> None:
    await interaction.response.send_message(
        embed=rules_embed(language),
        ephemeral=True,
    )
