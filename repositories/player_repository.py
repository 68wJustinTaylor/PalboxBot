"""
Repository responsible for player database operations.
"""

import sqlite3

from core.database import Database
from models.player import Player


class PlayerRepository:
    """Handles CRUD operations for Player objects."""

    def __init__(self, database: Database):
        self.database = database

    def player_exists(self, discord_id: int) -> bool:
        """Returns True if the player is already registered."""

        cursor = self.database.cursor()

        cursor.execute(
            "SELECT 1 FROM players WHERE discord_id = ?",
            (discord_id,),
        )

        return cursor.fetchone() is not None

    def create_player(self, player: Player) -> None:
        """Creates a new player."""

        cursor = self.database.cursor()

        cursor.execute(
            """
            INSERT INTO players
            (
                discord_id,
                discord_username,
                display_name,
                reputation,
                registered_at
            )
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                player.discord_id,
                player.discord_username,
                player.display_name,
                player.reputation,
                player.registered_at,
            ),
        )

        self.database.commit()