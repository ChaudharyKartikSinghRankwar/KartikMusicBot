from pytgcalls import PyTgCalls
from pyrogram import Client


class PlayerManager:

    def __init__(self, app: Client):
        self.app = app
        self.call = PyTgCalls(app)

    async def start(self):
        await self.call.start()
        print("🎧 Voice Chat system started!")

    async def join(self, chat_id: int):
        print(f"🎵 Joining voice chat: {chat_id}")

    async def leave(self, chat_id: int):
        print(f"👋 Leaving voice chat: {chat_id}")