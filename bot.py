import asyncio

import discord

from discord.ext import commands

from core.database import DatabaseManager
from core.logger import setup_logger
from core.settings import settings

from core.settings import settings
from core.logger import setup_logger

logger = setup_logger()

if settings.DISCORD_TOKEN is None:
    raise ValueError("DISCORD_TOKEN was not found. Check your .env file.")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix=settings.COMMAND_PREFIX, intents=intents)


@bot.event
async def on_ready():
    logger.info(f"Logged in as {bot.user}")
    logger.info(f"{settings.BOT_NAME} v{settings.VERSION} is online and ready.")


async def load_cogs():
    await bot.load_extension("cogs.general")
    logger.info("Loaded cog: general")


async def main():
    async with bot:

        database = DatabaseManager()
        database.initialize()

        await load_cogs()
        await bot.start(settings.DISCORD_TOKEN)


asyncio.run(main())