"""
Economy service for PalboxBot.

Handles PalCredits economy business logic.
"""

from datetime import datetime, timedelta

from models.transaction_type import TransactionType
from repositories.economy_repository import EconomyRepository


class EconomyService:
    """Service for PalCredits economy logic."""

    WORK_REWARD = 50
    WORK_COOLDOWN_HOURS = 8

    def __init__(self, economy_repository: EconomyRepository) -> None:
        """Initialize the economy service."""

        self.economy_repository = economy_repository

    def ensure_account(self, discord_id: int) -> None:
        """Ensure a player has an economy account."""

        self.economy_repository.create_account(discord_id)

    def get_balance(self, discord_id: int) -> int:
        """Return a player's PalCredits balance."""

        self.ensure_account(discord_id)

        return self.economy_repository.get_balance(discord_id)

    def transfer(
        self,
        from_discord_id: int,
        to_discord_id: int,
        amount: int,
    ) -> None:
        """Transfer PalCredits from one player to another."""

        if amount <= 0:
            raise ValueError("Transfer amount must be greater than zero.")

        if from_discord_id == to_discord_id:
            raise ValueError("You cannot transfer PalCredits to yourself.")

        sender_balance = self.get_balance(from_discord_id)

        if sender_balance < amount:
            raise ValueError("You do not have enough PalCredits.")

        self.economy_repository.transfer(
            from_discord_id,
            to_discord_id,
            amount,
            "Player transfer",
        )

    def work(self, discord_id: int) -> int:
        """Reward a player with PalCredits for working."""

        self.ensure_account(discord_id)

        last_work_time = self.economy_repository.get_last_work_time(discord_id)

        if last_work_time is not None:
            last_work_datetime = datetime.strptime(
                last_work_time,
                "%Y-%m-%d %H:%M:%S",
            )

            next_work_time = last_work_datetime + timedelta(
                hours=self.WORK_COOLDOWN_HOURS,
            )

            if datetime.utcnow() < next_work_time:
                remaining = next_work_time - datetime.utcnow()
                hours = remaining.seconds // 3600
                minutes = (remaining.seconds % 3600) // 60

                raise ValueError(
                    f"You can work again in {hours}h {minutes}m."
                )

        amount = self.WORK_REWARD

        self.economy_repository.deposit(
            discord_id,
            amount,
            TransactionType.WORK,
            "Work reward",
        )

        return amount

    def admin_deposit(
        self,
        discord_id: int,
        amount: int,
        note: str = "Admin deposit",
    ) -> None:
        """Deposit PalCredits into a player's account."""

        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")

        self.economy_repository.deposit(
            discord_id,
            amount,
            TransactionType.ADMIN,
            note,
        )

    def admin_withdraw(
        self,
        discord_id: int,
        amount: int,
        note: str = "Admin withdraw",
    ) -> None:
        """Withdraw PalCredits from a player's account."""

        if amount <= 0:
            raise ValueError("Withdraw amount must be greater than zero.")

        balance = self.get_balance(discord_id)

        if balance < amount:
            raise ValueError("Player does not have enough PalCredits.")

        self.economy_repository.withdraw(
            discord_id,
            amount,
            TransactionType.ADMIN,
            note,
        )

    def get_transactions(
        self,
        discord_id: int,
        limit: int = 10,
    ):
        """Return recent economy transactions for a player."""

        self.ensure_account(discord_id)

        return self.economy_repository.get_transactions(discord_id, limit)