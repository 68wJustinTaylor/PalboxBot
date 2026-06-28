"""
Business logic for Community Stars.
"""

from datetime import datetime, timedelta

import discord

from repositories.star_repository import StarRepository


class StarService:
    """Handles Community Star logic."""

    COOLDOWN = timedelta(hours=12)

    def __init__(self, repository: StarRepository):
        self.repository = repository

    def can_award_star(
        self,
        giver: discord.Member,
        receiver: discord.Member,
    ) -> tuple[bool, str | None]:
        """
        Validate whether a star can be awarded.

        Returns:
            (True, None) if valid
            (False, error_message) otherwise
        """

        if giver.id == receiver.id:
            return False, "⭐ You cannot award stars to yourself."

        if receiver.bot:
            return False, "⭐ You cannot award stars to bots."

        last_award = self.repository.get_last_award_time(giver.id)

        if last_award is None:
            return True, None

        last_award = datetime.fromisoformat(last_award)

        remaining = self.COOLDOWN - (datetime.utcnow() - last_award)

        if remaining.total_seconds() > 0:

            hours, remainder = divmod(int(remaining.total_seconds()), 3600)
            minutes, _ = divmod(remainder, 60)

            return (
                False,
                f"⭐ Please wait **{hours}h {minutes}m** before issuing more stars.",
            )

        return True, None

    def award_star(
        self,
        giver: discord.Member,
        receiver: discord.Member,
    ) -> None:
        """Award one Community Star."""

        awarded_at = datetime.utcnow().isoformat()

        self.repository.add_star_award(
            giver_id=giver.id,
            receiver_id=receiver.id,
            awarded_at=awarded_at,
        )

        self.repository.increment_stars(receiver.id)

    def get_leaderboard(self) -> list[tuple[str, int]]:
        """Return the Community Stars leaderboard."""

        return self.repository.get_leaderboard()