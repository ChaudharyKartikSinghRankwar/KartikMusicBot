from pyrogram import filters


def register_commands(app):

    @app.on_message(filters.command("start"))
    async def start_command(client, message):
        await message.reply_text(
            "🎵 **Music Bot Online!**\n\n"
            "मैं Telegram Voice Chat में music play कर सकता हूँ. 🔥\n\n"
            "🎧 /play - Music Play\n"
            "📜 /queue - Queue\n"
            "⏭ /skip - Next Song\n"
            "⏸ /pause - Pause\n"
            "▶️ /resume - Resume\n"
            "⏹ /stop - Stop\n"
            "🎙 /join - Join Voice Chat\n"
            "👋 /leave - Leave Voice Chat"
        )


    @app.on_message(filters.command("help"))
    async def help_command(client, message):
        await message.reply_text(
            "🎵 **Music Bot Commands**\n\n"
            "/play <song> - Play music\n"
            "/queue - Show queue\n"
            "/skip - Skip song\n"
            "/pause - Pause music\n"
            "/resume - Resume music\n"
            "/stop - Stop player\n"
            "/join - Join Voice Chat\n"
            "/leave - Leave Voice Chat"
        )


    @app.on_message(filters.command("join"))
    async def join_command(client, message):
        await message.reply_text(
            "🎧 Voice Chat join करने की कोशिश कर रहा हूँ..."
        )


    @app.on_message(filters.command("leave"))
    async def leave_command(client, message):
        await message.reply_text(
            "👋 Voice Chat से निकल रहा हूँ..."
        )
