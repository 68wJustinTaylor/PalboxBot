"""
General commands for PalboxBot.
"""
from utils.leaderboard_view import StarsLeaderboardView

from datetime import datetime

import discord
from discord.ext import commands
from core.settings import settings


class General(commands.Cog):
    """General community commands."""

    def __init__(self, bot: commands.Bot):
        self.bot = bot

    def get_community_rank(self, member: discord.Member) -> str:
        """Return the highest Palbox Online community rank for a member."""

        rank_order = [
            "Founder",
            "Overseer",
            "Warden",
            "Founding Member",
            "Settler",
            "New Arrival",
        ]

        member_role_names = [role.name for role in member.roles]

        for rank in rank_order:
            for role_name in member_role_names:
                if rank in role_name:
                    return rank

        return "Unranked"

    @commands.command(name="ping")
    async def ping(self, ctx: commands.Context) -> None:
        """Check if PalboxBot is online."""

        await ctx.send("Pong! PalboxBot is online.")

    @commands.command(name="register")
    async def register(self, ctx: commands.Context) -> None:
        """Register a Discord member as a Palbox Online player."""

        player = self.bot.player_service.register_player(
            discord_id=ctx.author.id,
            discord_username=ctx.author.name,
            display_name=ctx.author.display_name,
        )

        if player is None:
            await ctx.send("You are already registered with Palbox Online.")
            return

        registered_date = datetime.fromisoformat(player.registered_at)

        embed = discord.Embed(
            title="🎉 Welcome to Palbox Online!",
            description="Your Palbox Online registration is complete.",
            color=settings.EMBED_COLOR,
        )

        embed.add_field(name="Citizen", value=player.display_name, inline=True)
        embed.add_field(name="Stars", value=str(player.stars), inline=True)
        embed.add_field(
            name="Registered",
            value=registered_date.strftime("%B %d, %Y"),
            inline=False,
        )

        embed.set_footer(text="Use .passport soon to view your Palbox Passport.")

        await ctx.send(embed=embed)

    @commands.command(name="passport")
    async def passport(self, ctx: commands.Context) -> None:
        """Display a registered player's Palbox Passport."""

        player = self.bot.player_service.get_player(ctx.author.id)

        if player is None:
            await ctx.send("You are not registered yet. Use `.register` first.")
            return

        registered_date = datetime.fromisoformat(player.registered_at)
        community_rank = self.get_community_rank(ctx.author)

        embed = discord.Embed(
            title="🪪 Palbox Passport",
            description="Official citizen profile for Palbox Online.",
            color=settings.EMBED_COLOR,
        )

        embed.set_thumbnail(url=ctx.author.display_avatar.url)

        embed.add_field(name="Citizen", value=player.display_name, inline=True)
        embed.add_field(name="Stars", value=str(player.stars), inline=True)
        embed.add_field(name="\u200b", value="\u200b", inline=True)

        embed.add_field(
            name="Registered",
            value=registered_date.strftime("%B %d, %Y"),
            inline=True,
        )

        embed.add_field(
            name="Community Rank",
            value=community_rank,
            inline=True,
        )

        embed.add_field(name="\u200b", value="\u200b", inline=True)

        embed.add_field(name="Current Title", value="None", inline=True)
        embed.add_field(name="Event Titles", value="None", inline=True)
        embed.add_field(name="\u200b", value="\u200b", inline=True)

        embed.set_footer(text="Palbox Online • Citizen Passport")

        await ctx.send(embed=embed)


    @commands.command(name="stars")
    async def stars(self, ctx: commands.Context, member: discord.Member) -> None:
        """Award one Community Star to another registered citizen."""

        receiver = self.bot.player_service.get_player(member.id)

        if receiver is None:
            await ctx.send(f"⭐ {member.display_name} is not registered yet.")
            return

        can_award, error_message = self.bot.star_service.can_award_star(
            giver=ctx.author,
            receiver=member,
        )

        if not can_award:
            await ctx.send(error_message)
            return

        self.bot.star_service.award_star(
            giver=ctx.author,
            receiver=member,
        )

        updated_receiver = self.bot.player_service.get_player(member.id)

        await ctx.send(
            f"⭐ {ctx.author.display_name} awarded 1 star to "
            f"{member.display_name}! They now have "
            f"**{updated_receiver.stars}** stars."
        )

    @commands.command(name="starslb")
    async def stars_leaderboard(self, ctx: commands.Context) -> None:
        """Display the paginated Community Stars leaderboard."""

        leaderboard = self.bot.star_service.get_leaderboard()

        view = StarsLeaderboardView(
            leaderboard=leaderboard,
            owner_id=ctx.author.id,
        )

        await ctx.send(
            embed=view.build_embed(),
            view=view,
        )


async def setup(bot: commands.Bot) -> None:
    """Load the General cog."""

    await bot.add_cog(General(bot))