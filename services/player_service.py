"""
Business logic for player operations.
"""

from models.player import Player
from repositories.player_repository import PlayerRepository


class PlayerService:
    """Handles player-related business logic."""

    def __init__(self, repository: PlayerRepository):
        self.repository = repository

    def register_player(
        self,
        discord_id: int,
        discord_username: str,
        display_name: str,
    ) -> Player | None:
        """
        Register a player.

        Returns:
            Player if registration succeeded.
            None if the player already exists.
        """

        if self.repository.player_exists(discord_id):
            return None

        player = Player(
            discord_id=discord_id,
            discord_username=discord_username,
            display_name=display_name,
        )

        self.repository.create_player(player)

        return player
    
    def get_player(self, discord_id: int) -> Player | None:
        """Return a registered player by Discord ID."""

        return self.repository.get_player(discord_id)