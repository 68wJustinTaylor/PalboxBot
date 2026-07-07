"""
Player model for PalboxBot.

Represents a registered community member.
"""

from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class Player:
    """Represents a player within Palbox Online."""

    discord_id: int
    discord_username: str
    display_name: str
    stars: int = 0
    registered_at: str = ""
    game_account_type: str | None = None
    game_account_id: str | None = None
    starter_kit_claimed: int = 0

    def __post_init__(self) -> None:
        """Automatically populate the creation timestamp."""

        if not self.registered_at:
            self.registered_at = datetime.utcnow().isoformat()