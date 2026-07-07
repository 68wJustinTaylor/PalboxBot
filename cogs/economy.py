"""
Economy cog for PalboxBot.

Handles Discord commands related to PalCredits.
"""

from core.settings import settings

import discord
from discord.ext import commands

from utils.economy_view import EconomyView
from services.economy_service import EconomyService


class EconomyCog(commands.Cog):
    """Discord commands for the PalCredits economy."""

    def __init__(self, bot: commands.Bot, economy_service: EconomyService) -> None:
        """Initialize the economy cog."""

        self.bot = bot
        self.economy_service = economy_service

    @commands.group(name="palbank", invoke_without_command=True)
    async def palbank(
        self,
        ctx: commands.Context,
        member: discord.Member | None = None,
    ) -> None:
        """View your PalCredits balance or another player's balance."""

        target = member or ctx.author

        balance = self.economy_service.get_balance(target.id)

        await ctx.send(
            embed=EconomyView.balance(
                target,
                balance,
            )
        )

    @palbank.command(name="transfer")
    async def transfer(
        self,
        ctx: commands.Context,
        amount: int,
        member: discord.Member,
    ) -> None:
        """Transfer PalCredits to another player."""

        try:
            self.economy_service.transfer(
                ctx.author.id,
                member.id,
                amount,
            )

        except ValueError as error:
            await ctx.send(
                embed=EconomyView.error(str(error))
            )
            return

        await ctx.send(
            embed=EconomyView.transfer(
                ctx.author,
                member,
                amount,
            )
        )

    @commands.command(name="work")
    async def work(self, ctx: commands.Context) -> None:
        """Earn PalCredits by working."""

        try:
            amount = self.economy_service.work(ctx.author.id)

        except ValueError as error:
            await ctx.send(
                embed=EconomyView.error(str(error))
            )
            return

        balance = self.economy_service.get_balance(ctx.author.id)

        await ctx.send(
            embed=EconomyView.work(
                ctx.author,
                amount,
                balance,
            )
        )


async def setup(bot: commands.Bot) -> None:
    """Load the economy cog."""

    await bot.add_cog(EconomyCog(bot, bot.economy_service))