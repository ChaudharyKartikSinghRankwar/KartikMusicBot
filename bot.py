import os
import logging

from pyrogram import Client
from dotenv import load_dotenv

from handlers.commands import register_commands


# ─────────────────────────────────────
# ENVIRONMENT
# ─────────────────────────────────────

load_dotenv()

API_ID = int(os.getenv("API_ID", "0"))
API_HASH = os.getenv("API_HASH", "")
BOT_TOKEN = os.getenv("BOT_TOKEN", "")


# ─────────────────────────────────────
# LOGGING
# ─────────────────────────────────────

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

logger = logging.getLogger("MusicBot")


# ─────────────────────────────────────
# VALIDATION
# ─────────────────────────────────────

if not API_ID or not API_HASH or not BOT_TOKEN:
    raise ValueError(
        "❌ API_ID, API_HASH और BOT_TOKEN .env में सेट करो!"
    )


# ─────────────────────────────────────
# BOT
# ─────────────────────────────────────

app = Client(
    "telegram_music_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
)




register_commands(app)


# ─────────────────────────────────────
# STARTUP
# ─────────────────────────────────────

@app.on_message()
async def test_message(client, message):

    if message.text == "/start":
        await message.reply_text(
            "🎵 **Music Bot Online!**\n\n"
            "🔥 Voice Chat Music Player\n"
            "🎧 Play • Queue • Skip • Pause\n\n"
            "Coming soon... 🚀"
        )


# ─────────────────────────────────────
# RUN
# ─────────────────────────────────────

if __name__ == "__main__":

    logger.info("🎵 Starting Music Bot...")

    app.run()
