"""
Repository responsible for Community Stars database operations.
"""

from core.database import Database


class StarRepository:
    """Handles database operations for Community Stars."""

    def __init__(self, database: Database):
        self.database = database

    def get_last_award_time(self, giver_id: int) -> str | None:
        """Return the last time a citizen awarded stars, or None if never."""

        cursor = self.database.cursor()

        cursor.execute(
            """
            SELECT awarded_at
            FROM star_awards
            WHERE giver_id = ?
            ORDER BY awarded_at DESC
            LIMIT 1
            """,
            (giver_id,),
        )

        row = cursor.fetchone()

        if row is None:
            return None

        return row[0]

    def add_star_award(
        self,
        giver_id: int,
        receiver_id: int,
        awarded_at: str,
    ) -> None:
        """Record a star award."""

        cursor = self.database.cursor()

        cursor.execute(
            """
            INSERT INTO star_awards
            (
                giver_id,
                receiver_id,
                awarded_at
            )
            VALUES (?, ?, ?)
            """,
            (
                giver_id,
                receiver_id,
                awarded_at,
            ),
        )

        self.database.commit()

    def increment_stars(self, receiver_id: int) -> None:
        """Increase a citizen's star count by one."""

        cursor = self.database.cursor()

        cursor.execute(
            """
            UPDATE players
            SET stars = stars + 1
            WHERE discord_id = ?
            """,
            (receiver_id,),
        )

        self.database.commit()

    def get_leaderboard(self) -> list[tuple[str, int]]:
        """Return all citizens ordered by star count."""

        cursor = self.database.cursor()

        cursor.execute(
            """
            SELECT display_name, stars
            FROM players
            ORDER BY stars DESC, display_name ASC
            """
        )

        return cursor.fetchall()