import asyncio

import discord

from discord.ext import commands

from core.database import Database
from repositories.player_repository import PlayerRepository
from services.player_service import PlayerService

from repositories.star_repository import StarRepository
from services.star_service import StarService

from repositories.economy_repository import EconomyRepository
from services.economy_service import EconomyService

from core.logger import setup_logger
from core.settings import settings

logger = setup_logger()

if settings.DISCORD_TOKEN is None:
    raise ValueError("DISCORD_TOKEN was not found. Check your .env file.")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix=settings.COMMAND_PREFIX, intents=intents)


@bot.event
async def on_ready():
    logger.info(f"Logged in as {bot.user}")
    logger.info(f"{settings.BOT_NAME} v{settings.VERSION} is online and ready.")
    logger.info(f"Loaded commands: {[command.name for command in bot.commands]}")

@bot.event
async def on_command_error(ctx: commands.Context, error: commands.CommandError):
    logger.error(f"Command error in {ctx.command}: {error}", exc_info=error)
    await ctx.send(f"Command error: `{type(error).__name__}: {error}`")

async def load_cogs():
    await bot.load_extension("cogs.general")
    logger.info("Loaded cog: general")

    await bot.load_extension("cogs.onboarding")
    logger.info("Loaded cog: onboarding")

    await bot.load_extension("cogs.economy")
    logger.info("Loaded cog: economy")


async def main():
    async with bot:

        database = Database()
        database.initialize()

        player_repository = PlayerRepository(database)
        star_repository = StarRepository(database)
        economy_repository = EconomyRepository(database)

        bot.player_service = PlayerService(player_repository)
        bot.star_service = StarService(star_repository)
        bot.economy_service = EconomyService(economy_repository)

        await load_cogs()
        await bot.start(settings.DISCORD_TOKEN)


asyncio.run(main())