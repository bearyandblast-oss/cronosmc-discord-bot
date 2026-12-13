# cronosmc-discord-bot
Professional bilingual Discord bot for CronosMC Minecraft server: rules, staff applications, and support tickets.

## Features

- `/rules` - bilingual server rules
- `/staff` - opens the staff application card and form
- `/media` - opens the creator/media application card and form
- `/support` - opens a private support request
- `/report` - reports a player in a private thread
- `/pannello` - publishes a persistent ticket panel with a category dropdown in the current channel (Manage Server permission required)
- Staff applications require applicants to be at least 13 years old
- Creator/media applications require at least 50 subscribers or followers
- Support requests and player reports open private threads
- `/ping` - bot latency check
- All command replies use branded, bilingual CronosMC embeds; confirmations and errors have distinct colors.

Each slash command is implemented in its own module under `src/commands/`
(`staff.py`, `media.py`, `support.py`, `report.py`, `rules.py`, and `ping.py`).

## Setup

Python 3.11 or newer is required.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python main.py
```

Set `DISCORD_TOKEN` and, optionally, `GUILD_ID`, `STAFF_APPLICATION_CHANNEL_ID`,
and `TICKET_CHANNEL_ID`. Staff and creator/media applications are sent to the
application channel. Support and report threads are created under the ticket
channel. Invite the bot with:

- `applications.commands`
- `bot`
- `Send Messages`
- `Embed Links`
- `Create Private Threads`
- `Manage Threads`
