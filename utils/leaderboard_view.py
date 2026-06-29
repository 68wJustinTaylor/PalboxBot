"""
Discord UI view for paginated leaderboards.
"""

import math

import discord

from core.settings import settings



class StarsLeaderboardView(discord.ui.View):
    """Interactive paginated view for the Community Stars leaderboard."""

    PAGE_SIZE = 10

    def __init__(
        self,
        leaderboard: list[tuple[str, int]],
        owner_id: int,
    ):
        super().__init__(timeout=120)

        self.leaderboard = leaderboard
        self.owner_id = owner_id
        self.current_page = 0

        self.total_pages = max(
            1,
            math.ceil(len(self.leaderboard) / self.PAGE_SIZE),
        )

    async def interaction_check(self, interaction: discord.Interaction) -> bool:
        """Only allow the command author to use the buttons."""

        if interaction.user.id != self.owner_id:
            await interaction.response.send_message(
                "Only the citizen who opened this leaderboard can use these buttons.",
                ephemeral=True,
            )
            return False

        return True

    def build_embed(self) -> discord.Embed:
        """Build the leaderboard embed for the current page."""

        start_index = self.current_page * self.PAGE_SIZE
        end_index = start_index + self.PAGE_SIZE

        page_entries = self.leaderboard[start_index:end_index]

        embed = discord.Embed(
            title="⭐ Community Stars Leaderboard",
            description="Top citizens ranked by Community Stars.",
            color=settings.EMBED_COLOR,
        )

        if not page_entries:
            embed.add_field(
                name="No Citizens Found",
                value="No citizens have registered yet.",
                inline=False,
            )
        else:
            lines = []

            for index, (display_name, stars) in enumerate(
                page_entries,
                start=start_index + 1,
            ):
                lines.append(f"**#{index}** {display_name} — **{stars}** Stars")

            embed.add_field(
                name="Rankings",
                value="\n".join(lines),
                inline=False,
            )

        embed.set_footer(
            text=f"Page {self.current_page + 1} of {self.total_pages}"
        )

        return embed

    @discord.ui.button(label="X", style=discord.ButtonStyle.danger)
    async def close(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ) -> None:
        """Close the leaderboard message."""

        await interaction.message.delete()

    @discord.ui.button(label="←", style=discord.ButtonStyle.secondary)
    async def previous_page(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ) -> None:
        """Move to the previous leaderboard page."""

        self.current_page = (self.current_page - 1) % self.total_pages

        await interaction.response.edit_message(
            embed=self.build_embed(),
            view=self,
        )

    @discord.ui.button(label="→", style=discord.ButtonStyle.secondary)
    async def next_page(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button,
    ) -> None:
        """Move to the next leaderboard page."""

        self.current_page = (self.current_page + 1) % self.total_pages

        await interaction.response.edit_message(
            embed=self.build_embed(),
            view=self,
        )