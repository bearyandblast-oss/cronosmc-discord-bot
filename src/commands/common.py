import discord

from src.ticket_panel import RequestPanelView, request_embed


async def show_request(
    interaction: discord.Interaction,
    category: str,
    language: str = "it",
) -> None:
    embed = request_embed(category, language)
    if interaction.guild and interaction.guild.icon:
        embed.set_author(
            name="CRONOSMC  •  SUPPORT CENTER",
            icon_url=interaction.guild.icon.url,
        )
    await interaction.response.send_message(
        embed=embed,
        view=RequestPanelView(category, language),
        ephemeral=True,
    )
