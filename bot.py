import os

import discord
from discord.ext import commands
from dotenv import load_dotenv

print("Starting PalboxBot...")

load_dotenv()

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")

if DISCORD_TOKEN is None:
    raise ValueError("DISCORD_TOKEN was not found. Check your .env file.")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=".", intents=intents)


@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    print("PalboxBot is online and ready.")

@bot.event
async def on_message(message: discord.Message):
    print(f"[MESSAGE] {message.author}: {message.content}")

    await bot.process_commands(message)

@bot.command(name="ping")
async def ping(ctx):
    await ctx.send("Pong! PalboxBot is online.")


bot.run(DISCORD_TOKEN)