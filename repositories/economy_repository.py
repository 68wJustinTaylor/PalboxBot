"""
Economy repository for PalboxBot.

Handles all database operations related to PalCredits accounts
and economy transactions.
"""

from core.database import Database
from models.economy_transaction import EconomyTransaction
from models.transaction_type import TransactionType


class EconomyRepository:
    """Repository for PalCredits economy data."""

    def __init__(self, database: Database):
        """Initialize the economy repository."""

        self.database = database

    def create_account(self, discord_id: int) -> None:
        """Create an economy account if one does not already exist."""

        cursor = self.database.cursor()

        cursor.execute(
            """
            INSERT OR IGNORE INTO economy_accounts (
                discord_id,
                balance
            )
            VALUES (?, ?)
            """,
            (discord_id, 0),
        )

        self.database.commit()

    def get_balance(self, discord_id: int) -> int:
        """Return a player's PalCredits balance."""

        cursor = self.database.cursor()

        cursor.execute(
            """
            SELECT balance
            FROM economy_accounts
            WHERE discord_id = ?
            """,
            (discord_id,),
        )

        row = cursor.fetchone()

        if row is None:
            return 0

        return int(row[0])

    def deposit(
        self,
        discord_id: int,
        amount: int,
        transaction_type: TransactionType,
        note: str = "",
    ) -> None:
        """Deposit PalCredits into a player's account."""

        self.create_account(discord_id)

        cursor = self.database.cursor()

        cursor.execute(
            """
            UPDATE economy_accounts
            SET balance = balance + ?
            WHERE discord_id = ?
            """,
            (amount, discord_id),
        )

        self._log_transaction(
            cursor,
            None,
            discord_id,
            amount,
            transaction_type,
            note,
        )

        self.database.commit()

    def withdraw(
        self,
        discord_id: int,
        amount: int,
        transaction_type: TransactionType,
        note: str = "",
    ) -> None:
        """Withdraw PalCredits from a player's account."""

        self.create_account(discord_id)

        cursor = self.database.cursor()

        cursor.execute(
            """
            UPDATE economy_accounts
            SET balance = balance - ?
            WHERE discord_id = ?
            """,
            (amount, discord_id),
        )

        self._log_transaction(
            cursor,
            discord_id,
            None,
            amount,
            transaction_type,
            note,
        )

        self.database.commit()

    def transfer(
        self,
        from_discord_id: int,
        to_discord_id: int,
        amount: int,
        note: str = "",
    ) -> None:
        """Transfer PalCredits between two players."""

        self.create_account(from_discord_id)
        self.create_account(to_discord_id)

        cursor = self.database.cursor()

        cursor.execute(
            """
            UPDATE economy_accounts
            SET balance = balance - ?
            WHERE discord_id = ?
            """,
            (amount, from_discord_id),
        )

        cursor.execute(
            """
            UPDATE economy_accounts
            SET balance = balance + ?
            WHERE discord_id = ?
            """,
            (amount, to_discord_id),
        )

        self._log_transaction(
            cursor,
            from_discord_id,
            to_discord_id,
            amount,
            TransactionType.TRANSFER,
            note,
        )

        self.database.commit()

    def get_transactions(
        self,
        discord_id: int,
        limit: int = 10,
    ) -> list[EconomyTransaction]:
        """Return recent economy transactions for a player."""

        cursor = self.database.cursor()

        cursor.execute(
            """
            SELECT
                from_discord_id,
                to_discord_id,
                amount,
                transaction_type,
                created_at,
                note
            FROM economy_transactions
            WHERE from_discord_id = ?
               OR to_discord_id = ?
            ORDER BY created_at DESC
            LIMIT ?
            """,
            (discord_id, discord_id, limit),
        )

        rows = cursor.fetchall()

        return [
            EconomyTransaction(
                from_discord_id=row[0],
                to_discord_id=row[1],
                amount=row[2],
                transaction_type=row[3],
                created_at=row[4],
                note=row[5],
            )
            for row in rows
        ]

    def _log_transaction(
        self,
        cursor,
        from_discord_id: int | None,
        to_discord_id: int | None,
        amount: int,
        transaction_type: TransactionType,
        note: str,
    ) -> None:
        """Insert an economy transaction."""

        cursor.execute(
            """
            INSERT INTO economy_transactions (
                from_discord_id,
                to_discord_id,
                amount,
                transaction_type,
                created_at,
                note
            )
            VALUES (?, ?, ?, ?, datetime('now'), ?)
            """,
            (
                from_discord_id,
                to_discord_id,
                amount,
                transaction_type.value,
                note,
            ),
        )

    def get_last_work_time(self, discord_id: int) -> str | None:
        """Return the most recent work transaction time for a player."""

        cursor = self.database.cursor()

        cursor.execute(
            """
            SELECT created_at
            FROM economy_transactions
            WHERE to_discord_id = ?
                AND transaction_type = ?
            ORDER BY created_at DESC
            LIMIT 1
            """,
            (discord_id, TransactionType.WORK.value),
        )

        row = cursor.fetchone()

        if row is None:
            return None

        return row[0]