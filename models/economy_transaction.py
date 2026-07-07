"""
Economy transaction model for PalboxBot.

Represents a PalCredits transaction record.
"""

from dataclasses import dataclass


@dataclass(slots=True)
class EconomyTransaction:
    """Represents a PalCredits economy transaction."""

    from_discord_id: int | None
    to_discord_id: int | None
    amount: int
    transaction_type: str
    created_at: str
    note: str = ""