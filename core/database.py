"""
Database management for PalboxBot.

Responsible for:
- Opening the SQLite database
- Creating tables
- Returning database cursors
- Committing database transactions
"""

from pathlib import Path
import sqlite3

from core.logger import setup_logger

logger = setup_logger()

DATABASE_PATH = Path("data") / "palbox.db"


class Database:
    """Handles SQLite database connection and initialization."""

    def __init__(self):
        DATABASE_PATH.parent.mkdir(exist_ok=True)

        self.connection = sqlite3.connect(
            DATABASE_PATH,
            check_same_thread=False,
        )

        logger.info("Database connection established.")

    def initialize(self) -> None:
        """Create database tables if they do not exist."""

        cursor = self.connection.cursor()

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS players (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                discord_id INTEGER UNIQUE NOT NULL,
                discord_username TEXT NOT NULL,
                display_name TEXT NOT NULL,
                stars INTEGER DEFAULT 0,
                registered_at TEXT NOT NULL,
                last_seen TEXT,
                game_account_type TEXT,
                game_account_id TEXT,
                starter_kit_claimed INTEGER DEFAULT 0
            );
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS star_awards (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                giver_id INTEGER NOT NULL,
                receiver_id INTEGER NOT NULL,
                awarded_at TEXT NOT NULL
            );
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS economy_accounts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                discord_id INTEGER UNIQUE NOT NULL,
                balance INTEGER DEFAULT 0
            );
            """
        )

        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS economy_transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                from_discord_id INTEGER,
                to_discord_id INTEGER,
                amount INTEGER NOT NULL,
                transaction_type TEXT NOT NULL,
                created_at TEXT NOT NULL,
                note TEXT
            );
            """
        )

        self.connection.commit()

        logger.info("Database tables verified.")

    def cursor(self) -> sqlite3.Cursor:
        """Return a database cursor."""

        return self.connection.cursor()

    def commit(self) -> None:
        """Commit the current transaction."""

        self.connection.commit()

    def close(self) -> None:
        """Close the database connection."""

        self.connection.close()