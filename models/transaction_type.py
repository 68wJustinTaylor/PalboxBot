"""
Transaction type model for PalboxBot.

Defines valid economy transaction categories.
"""

from enum import StrEnum


class TransactionType(StrEnum):
    """Represents valid PalCredits transaction types."""

    WORK = "work"
    TRANSFER = "transfer"
    SHOP = "shop"
    ADMIN = "admin"
    STARTER_KIT = "starter_kit"