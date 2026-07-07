"""
Discord embed builders for the Palbox economy.
"""

import discord

from core.settings import settings


class EconomyView:
    """Builds embeds for economy commands."""

    @staticmethod
    def balance(
        member: discord.Member,
        balance: int,
    ) -> discord.Embed:
        """Build a PalBank balance embed."""

        embed = discord.Embed(
            title="🏦 PalBank",
            description=f"{member.mention} has **{balance:,} PalCredits**.",
            color=settings.EMBED_COLOR,
        )

        return embed

    @staticmethod
    def transfer(
        sender: discord.Member,
        receiver: discord.Member,
        amount: int,
    ) -> discord.Embed:
        """Build a successful transfer embed."""

        embed = discord.Embed(
            title="🏦 PalBank Transfer",
            description=(
                f"{sender.mention} transferred "
                f"**{amount:,} PalCredits** "
                f"to {receiver.mention}."
            ),
            color=settings.EMBED_COLOR,
        )

        return embed

    @staticmethod
    def work(
        member: discord.Member,
        amount: int,
        balance: int,
    ) -> discord.Embed:
        """Build a work reward embed."""

        embed = discord.Embed(
            title="🛠️ Work Complete",
            description=(
                f"{member.mention} earned "
                f"**{amount:,} PalCredits**."
            ),
            color=settings.EMBED_COLOR,
        )

        embed.add_field(
            name="Current Balance",
            value=f"**{balance:,} PalCredits**",
            inline=False,
        )

        return embed

    @staticmethod
    def error(message: str) -> discord.Embed:
        """Build an error embed."""

        return discord.Embed(
            title="❌ Error",
            description=message,
            color=discord.Color.red(),
        )