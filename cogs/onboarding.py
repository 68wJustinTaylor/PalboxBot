"""
Onboarding automation for PalboxBot.

Handles automatic role assignment for new members and rules acceptance.
"""

import discord
from discord.ext import commands

from core.logger import setup_logger
from core.settings import settings

logger = setup_logger()


class Onboarding(commands.Cog):
    """Handles new member onboarding."""

    def __init__(self, bot: commands.Bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member) -> None:
        """Assign New Arrival role when a member joins."""

        role = member.guild.get_role(settings.NEW_ARRIVAL_ROLE_ID)

        if role is None:
            logger.warning("New Arrival role was not found.")
            return

        await member.add_roles(role, reason="Automatic onboarding role assignment.")

        logger.info(f"Assigned New Arrival role to {member.display_name}.")

        welcome_channel = member.guild.get_channel(settings.WELCOME_CHANNEL_ID)

        if welcome_channel is None:
            logger.warning("Welcome channel was not found.")
            return

        embed = discord.Embed(
            title="👋 Welcome to Palbox Online!",
            description=(
                f"Welcome, {member.mention}!\n\n"
                "You've been assigned the 🌱 **New Arrival** role."
            ),
            color=settings.EMBED_COLOR,
        )

        embed.add_field(
            name="📖 Next Steps",
            value=(
                f"✅ Read the rules in <#{settings.RULES_CHANNEL_ID}>.\n"
                "🏕️ React with ✅ to become a **Settler**.\n"
                "🪪 Use `.register` to create your **Citizen Passport**.\n"
                "⭐ Begin earning **Community Stars**."
            ),
            inline=False,
        )

        embed.add_field(
            name="🌎 Welcome to the Community",
            value=(
                "We're excited to have you join Palbox Online. "
                "We hope you enjoy your adventure!"
            ),
            inline=False,
        )

        embed.set_thumbnail(url=member.display_avatar.url)

        embed.set_footer(
            text="PalboxBot • Your adventure begins here."
        )

        await welcome_channel.send(embed=embed)

    @commands.Cog.listener()
    async def on_raw_reaction_add(
        self,
        payload: discord.RawReactionActionEvent,
    ) -> None:
        """Promote a New Arrival to Settler after accepting the rules."""

        # Ignore reactions from bots
        if payload.member is None or payload.member.bot:
            return

        # Only watch the official rules message
        if payload.message_id != settings.RULES_MESSAGE_ID:
            return

        # Only accept the configured reaction
        if str(payload.emoji) != settings.RULES_REACTION:
            return
        
        guild = self.bot.get_guild(payload.guild_id)

        if guild is None:
            return

        member = guild.get_member(payload.user_id)

        if member is None:
            return

        new_arrival_role = guild.get_role(settings.NEW_ARRIVAL_ROLE_ID)
        settler_role = guild.get_role(settings.SETTLER_ROLE_ID)

        if settler_role in member.roles:
            return

        if new_arrival_role is not None:
            await member.remove_roles(
                new_arrival_role,
                reason="Accepted server rules.",
            )

        if settler_role is not None:
            await member.add_roles(
                settler_role,
                reason="Accepted server rules.",
            )

        logger.info(
            f"Promoted {member.display_name} from New Arrival to Settler."
        )

        welcome_channel = guild.get_channel(settings.WELCOME_CHANNEL_ID)

        if welcome_channel is None:
            logger.warning("Welcome channel was not found.")
            return

        congratulations_embed = discord.Embed(
            title="🎉 Congratulations!",
            description=(
                f"{member.mention}, you are now officially a "
                "🏕️ **Settler** of **Palbox Online!**"
            ),
            color=settings.EMBED_COLOR,
        )

        congratulations_embed.add_field(
            name="🪪 Your Next Step",
            value=(
                "Use `.register` to create your **Citizen Passport**.\n"
                "Once registered, you can begin earning ⭐ **Community Stars**!"
            ),
            inline=False,
        )

        congratulations_embed.add_field(
            name="🌎 Welcome to the Community",
            value=(
                "Thank you for taking the time to read and accept our rules. "
                "We're excited to have you with us!"
            ),
            inline=False,
        )

        congratulations_embed.set_thumbnail(url=member.display_avatar.url)

        congratulations_embed.set_footer(
            text="PalboxBot • Every great adventure starts somewhere."
        )

        await welcome_channel.send(embed=congratulations_embed)  

async def setup(bot: commands.Bot) -> None:
    """Load the Onboarding cog."""

    await bot.add_cog(Onboarding(bot))