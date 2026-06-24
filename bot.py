import os

import discord
from discord import app_commands
from dotenv import load_dotenv

print("Starting PalboxBot...")

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

print(f"Token Found: {DISCORD_TOKEN is not None}")

if DISCORD_TOKEN is None:
    raise ValueError("DISCORD_TOKEN was not found. Check your .env file.")


class PalboxBot(discord.Client):
    def __init__(self):
        intents = discord.Intents.default()
        super().__init__(intents=intents)

        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        print("Running setup_hook...")
        await self.tree.sync()
        print("Slash commands synced.")

    async def on_ready(self):
        print(f"Logged in as {self.user}")


bot = PalboxBot()


@bot.tree.command(name="ping", description="Check if PalboxBot is online.")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong! PalboxBot is online.")


print("Connecting to Discord...")

bot.run(DISCORD_TOKEN)