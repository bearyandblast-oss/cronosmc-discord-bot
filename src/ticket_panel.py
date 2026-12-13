import discord

from src.embeds import branded_embed, send_ephemeral_embed
from src.i18n import APPLICATION_ERROR, TICKET_ERROR

SUCCESS_COLOR = discord.Color.green()
ERROR_COLOR = discord.Color.red()

REQUEST_ICONS = {
    "staff": "🛡️",
    "media": "🎬",
    "support": "💬",
    "report": "🚨",
}

REQUEST_COPY = {
    "it": {
        "staff": {
            "title": "Candidatura Staff",
            "description": "Vuoi dare una mano a CronosMC? Raccontaci chi sei e perché saresti la persona giusta.",
            "requirements": "Almeno **13 anni** • Conoscere il regolamento • Essere attivi, maturi e rispettosi.",
            "next": "Prepara il tuo nickname Minecraft, la tua esperienza e la tua disponibilità.",
            "button": "Candidati allo staff",
        },
        "media": {
            "title": "Creator & Media",
            "description": "Crea contenuti su CronosMC e vuoi collaborare con noi? Inviaci il tuo profilo.",
            "requirements": "Almeno **50 iscritti o follower** • Contenuti Minecraft originali • Pubblicazioni regolari.",
            "next": "Prepara il link al canale e una breve descrizione dei tuoi contenuti.",
            "button": "Invia candidatura media",
        },
        "support": {
            "title": "Supporto CronosMC",
            "description": "Hai un problema o una domanda? Apri una richiesta privata e lo staff ti aiuterà.",
            "requirements": "Descrivi il problema in modo chiaro. Non condividere password o dati personali.",
            "next": "Dopo l'invio verrà creato un canale privato con lo staff.",
            "button": "Apri richiesta",
        },
        "report": {
            "title": "Segnalazione giocatore",
            "description": "Segnala una violazione delle regole in modo riservato.",
            "requirements": "Indica il nickname e spiega cosa è successo. Aggiungi prove se disponibili.",
            "next": "La segnalazione verrà inviata in un canale privato con lo staff.",
            "button": "Invia segnalazione",
        },
    },
    "en": {
        "staff": {
            "title": "Staff Application",
            "description": "Want to help CronosMC? Tell us who you are and why you'd be a great fit.",
            "requirements": "At least **13 years old** • Know the rules • Be active, mature, and respectful.",
            "next": "Have your Minecraft username, experience, and availability ready.",
            "button": "Apply for staff",
        },
        "media": {
            "title": "Creator & Media",
            "description": "Create CronosMC content and want to work with us? Send us your profile.",
            "requirements": "At least **50 subscribers or followers** • Original Minecraft content • Regular uploads.",
            "next": "Have your channel link and a short description of your content ready.",
            "button": "Apply as creator",
        },
        "support": {
            "title": "CronosMC Support",
            "description": "Have an issue or a question? Open a private request and our staff will help.",
            "requirements": "Describe the issue clearly. Never share passwords or personal information.",
            "next": "A private channel with staff will be created after submission.",
            "button": "Open a request",
        },
        "report": {
            "title": "Player Report",
            "description": "Report a rule violation privately to the staff team.",
            "requirements": "Include the player's username and what happened. Add evidence if available.",
            "next": "Your report will be sent in a private channel with staff.",
            "button": "Submit report",
        },
    },
}


def request_embed(category: str, language: str) -> discord.Embed:
    copy = REQUEST_COPY[language][category]
    embed = branded_embed(
        f"{REQUEST_ICONS[category]}  {copy['title']}",
        copy["description"],
        language=language,
        footer="CRONOSMC  •  CENTRO ASSISTENZA" if language == "it"
        else "CRONOSMC  •  COMMUNITY SUPPORT",
    )
    embed.add_field(
        name="REQUISITI" if language == "it" else "REQUIREMENTS",
        value=copy["requirements"],
        inline=False,
    )
    embed.add_field(
        name="PRIMA DI INIZIARE" if language == "it" else "BEFORE YOU START",
        value=copy["next"],
        inline=False,
    )
    return embed


def ticket_panel_embed(language: str = "it") -> discord.Embed:
    embed = branded_embed(
        "CENTRO ASSISTENZA CRONOSMC" if language == "it"
        else "CRONOSMC SUPPORT CENTER",
        (
            "Hai bisogno di una mano? Scegli il tipo di richiesta dal menu qui "
            "sotto: si aprirà un ticket privato con lo staff."
            if language == "it"
            else "Need a hand? Choose a request type from the menu below to "
            "open a private ticket with the staff team."
        ),
        language=language,
        footer="CRONOSMC  •  TICKET CENTER",
    )
    embed.add_field(
        name="📋 COSA TI SERVE?" if language == "it" else "📋 WHAT DO YOU NEED?",
        value=(
            "💬 **Supporto**  ·  Domande e problemi\n"
            "🚨 **Segnalazione**  ·  Comportamenti scorretti\n"
            "🛡️ **Staff**  ·  Candidature\n"
            "🎬 **Media**  ·  Creator e collaborazioni"
            if language == "it"
            else "💬 **Support**  ·  Questions and issues\n"
            "🚨 **Report**  ·  Rule violations\n"
            "🛡️ **Staff**  ·  Applications\n"
            "🎬 **Media**  ·  Creators and partnerships"
        ),
        inline=False,
    )
    embed.add_field(
        name="🔒 PRIVATO" if language == "it" else "🔒 PRIVATE",
        value=(
            "La conversazione sarà visibile solo a te e allo staff."
            if language == "it"
            else "Only you and the staff team can see the conversation."
        ),
        inline=False,
    )
    return embed


def meets_staff_age(value: str) -> bool:
    try:
        return int(value) >= 13
    except ValueError:
        return False


def meets_media_audience(value: str) -> bool:
    try:
        return int(value) >= 50
    except ValueError:
        return False


async def get_text_channel(
    interaction: discord.Interaction,
    channel_id: int | None,
    language: str,
    error: dict[str, str],
) -> discord.TextChannel | None:
    if channel_id is None:
        await send_ephemeral_embed(
            interaction,
            "CONFIGURAZIONE MANCANTE" if language == "it" else "CONFIGURATION REQUIRED",
            error[language],
            language=language,
            color=ERROR_COLOR,
        )
        return None

    channel = interaction.client.get_channel(channel_id)
    if channel is None:
        channel = await interaction.client.fetch_channel(channel_id)
    if not isinstance(channel, discord.TextChannel):
        await send_ephemeral_embed(
            interaction,
            "CONFIGURAZIONE MANCANTE" if language == "it" else "CONFIGURATION REQUIRED",
            error[language],
            language=language,
            color=ERROR_COLOR,
        )
        return None
    return channel


async def send_application(
    interaction: discord.Interaction,
    language: str,
    category: str,
    fields: list[tuple[str, str]],
) -> None:
    channel = await get_text_channel(
        interaction,
        interaction.client.settings.application_channel_id,
        language,
        APPLICATION_ERROR,
    )
    if channel is None:
        return

    embed = branded_embed(
        category,
        language=language,
        footer="CRONOSMC  •  NUOVA CANDIDATURA" if language == "it"
        else "CRONOSMC  •  NEW APPLICATION",
    )
    embed.timestamp = discord.utils.utcnow()
    embed.set_author(
        name=str(interaction.user),
        icon_url=interaction.user.display_avatar.url,
    )
    for name, value in fields:
        embed.add_field(name=name, value=value, inline=False)
    await channel.send(embed=embed)

    confirmation = (
        "Richiesta inviata allo staff." if language == "it"
        else "Your request has been sent to staff."
    )
    await send_ephemeral_embed(
        interaction,
        "RICHIESTA INVIATA" if language == "it" else "REQUEST SENT",
        confirmation,
        language=language,
        color=SUCCESS_COLOR,
    )


async def create_private_ticket(
    interaction: discord.Interaction,
    language: str,
    category: str,
    fields: list[tuple[str, str]],
) -> None:
    channel = await get_text_channel(
        interaction,
        interaction.client.settings.ticket_channel_id,
        language,
        TICKET_ERROR,
    )
    if channel is None:
        return

    username = "".join(
        character for character in interaction.user.name.lower()
        if character.isalnum() or character in "-_"
    )[:30]
    thread = await channel.create_thread(
        name=f"{category.lower().replace(' ', '-')}-{username}",
        type=discord.ChannelType.private_thread,
        reason=f"CronosMC {category}",
    )
    await thread.add_user(interaction.user)

    embed = branded_embed(
        category,
        language=language,
        footer="CRONOSMC  •  RICHIESTA PRIVATA" if language == "it"
        else "CRONOSMC  •  PRIVATE REQUEST",
    )
    embed.timestamp = discord.utils.utcnow()
    embed.set_author(
        name=str(interaction.user),
        icon_url=interaction.user.display_avatar.url,
    )
    for name, value in fields:
        embed.add_field(name=name, value=value, inline=False)
    await thread.send(embed=embed)

    confirmation = (
        f"Ticket aperto: {thread.mention}" if language == "it"
        else f"Ticket opened: {thread.mention}"
    )
    await send_ephemeral_embed(
        interaction,
        "TICKET APERTO" if language == "it" else "TICKET OPENED",
        confirmation,
        language=language,
        color=SUCCESS_COLOR,
    )


class StaffApplicationModal(discord.ui.Modal):
    def __init__(self, language: str):
        title = "Candidatura Staff" if language == "it" else "Staff Application"
        super().__init__(title=title)
        self.language = language
        self.age = discord.ui.TextInput(
            label="Età (minimo 13) / Age (minimum 13)",
            placeholder="Inserisci solo la tua età / Enter your age",
            required=True,
            max_length=2,
        )
        self.minecraft_name = discord.ui.TextInput(
            label="Nickname Minecraft",
            required=True,
            max_length=32,
        )
        self.experience = discord.ui.TextInput(
            label="Esperienza e attività / Experience and activity",
            style=discord.TextStyle.paragraph,
            required=True,
            max_length=700,
        )
        self.motivation = discord.ui.TextInput(
            label="Perché vuoi entrare nello staff?",
            style=discord.TextStyle.paragraph,
            required=True,
            max_length=700,
        )
        self.add_item(self.age)
        self.add_item(self.minecraft_name)
        self.add_item(self.experience)
        self.add_item(self.motivation)

    async def on_submit(self, interaction: discord.Interaction) -> None:
        age_value = str(self.age)
        try:
            age = int(age_value)
        except ValueError:
            message = "Inserisci un'età valida." if self.language == "it" else "Enter a valid age."
            await send_ephemeral_embed(
                interaction,
                "ERRORE" if self.language == "it" else "ERROR",
                message,
                language=self.language,
                color=ERROR_COLOR,
            )
            return
        if not meets_staff_age(age_value):
            message = (
                "Per candidarti devi avere almeno 13 anni."
                if self.language == "it"
                else "You must be at least 13 to apply."
            )
            await send_ephemeral_embed(
                interaction,
                "REQUISITO NON SODDISFATTO" if self.language == "it" else "REQUIREMENT NOT MET",
                message,
                language=self.language,
                color=ERROR_COLOR,
            )
            return

        category = "Candidatura Staff" if self.language == "it" else "Staff Application"
        await send_application(
            interaction,
            self.language,
            category,
            [
                ("Età / Age", str(age)),
                ("Minecraft", str(self.minecraft_name)),
                ("Esperienza / Experience", str(self.experience)),
                ("Motivazione / Motivation", str(self.motivation)),
            ],
        )


class MediaApplicationModal(discord.ui.Modal):
    def __init__(self, language: str):
        title = "Candidatura Creator / Media" if language == "it" else "Creator / Media Application"
        super().__init__(title=title)
        self.language = language
        self.platform = discord.ui.TextInput(
            label="Piattaforma e canale / Platform and channel",
            required=True,
            max_length=100,
        )
        self.followers = discord.ui.TextInput(
            label="Iscritti o follower (minimo 50)",
            required=True,
            max_length=10,
        )
        self.link = discord.ui.TextInput(
            label="Link del canale / Channel link",
            required=True,
            max_length=200,
        )
        self.schedule = discord.ui.TextInput(
            label="Contenuti e frequenza / Content and schedule",
            style=discord.TextStyle.paragraph,
            required=True,
            max_length=700,
        )
        self.add_item(self.platform)
        self.add_item(self.followers)
        self.add_item(self.link)
        self.add_item(self.schedule)

    async def on_submit(self, interaction: discord.Interaction) -> None:
        followers_value = str(self.followers)
        try:
            followers = int(followers_value)
        except ValueError:
            message = (
                "Inserisci un numero valido."
                if self.language == "it"
                else "Enter a valid number."
            )
            await send_ephemeral_embed(
                interaction,
                "ERRORE" if self.language == "it" else "ERROR",
                message,
                language=self.language,
                color=ERROR_COLOR,
            )
            return
        if not meets_media_audience(followers_value):
            message = (
                "Per candidarti servono almeno 50 iscritti o follower."
                if self.language == "it"
                else "You need at least 50 subscribers or followers to apply."
            )
            await send_ephemeral_embed(
                interaction,
                "REQUISITO NON SODDISFATTO" if self.language == "it" else "REQUIREMENT NOT MET",
                message,
                language=self.language,
                color=ERROR_COLOR,
            )
            return
        category = "Candidatura Creator / Media" if self.language == "it" else "Creator / Media Application"
        await send_application(
            interaction,
            self.language,
            category,
            [
                ("Piattaforma / Platform", str(self.platform)),
                ("Iscritti o follower / Subscribers or followers", str(followers)),
                ("Link", str(self.link)),
                ("Contenuti / Content", str(self.schedule)),
            ],
        )


class SupportModal(discord.ui.Modal):
    def __init__(self, language: str):
        title = "Richiesta di supporto" if language == "it" else "Support request"
        super().__init__(title=title)
        self.language = language
        self.subject = discord.ui.TextInput(
            label="Oggetto / Subject",
            required=True,
            max_length=100,
        )
        self.details = discord.ui.TextInput(
            label="Descrivi il problema / Describe the issue",
            style=discord.TextStyle.paragraph,
            required=True,
            max_length=1500,
        )
        self.add_item(self.subject)
        self.add_item(self.details)

    async def on_submit(self, interaction: discord.Interaction) -> None:
        category = "Supporto" if self.language == "it" else "Support"
        await create_private_ticket(
            interaction,
            self.language,
            category,
            [
                ("Oggetto / Subject", str(self.subject)),
                ("Dettagli / Details", str(self.details)),
            ],
        )


class ReportModal(discord.ui.Modal):
    def __init__(self, language: str):
        title = "Segnalazione giocatore" if language == "it" else "Player report"
        super().__init__(title=title)
        self.language = language
        self.player = discord.ui.TextInput(
            label="Nickname del giocatore / Player name",
            required=True,
            max_length=100,
        )
        self.details = discord.ui.TextInput(
            label="Cosa è successo? / What happened?",
            style=discord.TextStyle.paragraph,
            required=True,
            max_length=1200,
        )
        self.evidence = discord.ui.TextInput(
            label="Prove (link, opzionale) / Evidence (link, optional)",
            required=False,
            max_length=300,
        )
        self.add_item(self.player)
        self.add_item(self.details)
        self.add_item(self.evidence)

    async def on_submit(self, interaction: discord.Interaction) -> None:
        category = "Segnalazione" if self.language == "it" else "Player Report"
        evidence = str(self.evidence).strip() or (
            "Non fornita" if self.language == "it" else "Not provided"
        )
        await create_private_ticket(
            interaction,
            self.language,
            category,
            [
                ("Giocatore / Player", str(self.player)),
                ("Dettagli / Details", str(self.details)),
                ("Prove / Evidence", evidence),
            ],
        )


class OpenRequestButton(discord.ui.Button):
    def __init__(self, category: str, language: str):
        copy = REQUEST_COPY[language][category]
        super().__init__(
            label=copy["button"],
            style=discord.ButtonStyle.primary,
            emoji=REQUEST_ICONS[category],
            custom_id=f"cronosmc:open:{category}:{language}",
        )
        self.category = category
        self.language = language

    async def callback(self, interaction: discord.Interaction) -> None:
        modal_types = {
            "staff": StaffApplicationModal,
            "media": MediaApplicationModal,
            "support": SupportModal,
            "report": ReportModal,
        }
        await interaction.response.send_modal(
            modal_types[self.category](self.language)
        )


class RequestPanelView(discord.ui.View):
    def __init__(self, category: str, language: str = "it"):
        super().__init__(timeout=None)
        self.add_item(OpenRequestButton(category, language))


class TicketPanelView(discord.ui.View):
    def __init__(self, language: str = "it"):
        super().__init__(timeout=None)
        self.add_item(TicketCategorySelect(language))


class TicketCategorySelect(discord.ui.Select):
    def __init__(self, language: str):
        labels = {
            "it": {
                "placeholder": "Scegli il tipo di richiesta...",
                "descriptions": {
                    "support": "Domande e problemi",
                    "report": "Segnala una violazione delle regole",
                    "staff": "Candidati per entrare nello staff",
                    "media": "Creator e collaborazioni",
                },
            },
            "en": {
                "placeholder": "Choose a request type...",
                "descriptions": {
                    "support": "Questions and issues",
                    "report": "Report a rule violation",
                    "staff": "Apply to join the staff team",
                    "media": "Creators and partnerships",
                },
            },
        }[language]
        self.language = language
        super().__init__(
            placeholder=labels["placeholder"],
            min_values=1,
            max_values=1,
            custom_id=f"cronosmc:ticket-category:{language}",
            options=[
                discord.SelectOption(
                    label=REQUEST_COPY[language][category]["title"],
                    value=category,
                    description=labels["descriptions"][category],
                    emoji=REQUEST_ICONS[category],
                )
                for category in ("support", "report", "staff", "media")
            ],
        )

    async def callback(self, interaction: discord.Interaction) -> None:
        modal_types = {
            "staff": StaffApplicationModal,
            "media": MediaApplicationModal,
            "support": SupportModal,
            "report": ReportModal,
        }
        await interaction.response.send_modal(
            modal_types[self.values[0]](self.language)
        )
