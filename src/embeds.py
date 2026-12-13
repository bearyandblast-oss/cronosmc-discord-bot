import discord


ORANGE = discord.Color.from_rgb(242, 164, 48)
BRAND_NAME = "CRONOSMC  •  COMMUNITY"
BRAND_FOOTERS = {
    "it": "CRONOSMC  •  COMMUNITY UFFICIALE",
    "en": BRAND_NAME,
}


def branded_embed(
    title: str,
    description: str | None = None,
    *,
    language: str = "it",
    footer: str | None = None,
    color: discord.Color = ORANGE,
) -> discord.Embed:
    embed = discord.Embed(
        title=f"✦  {title}",
        description=description,
        color=color,
    )
    embed.set_footer(text=footer or BRAND_FOOTERS[language])
    return embed


async def send_ephemeral_embed(
    interaction: discord.Interaction,
    title: str,
    description: str,
    *,
    language: str = "it",
    color: discord.Color = ORANGE,
) -> None:
    embed = branded_embed(
        title,
        description,
        language=language,
        color=color,
    )
    await interaction.response.send_message(embed=embed, ephemeral=True)
