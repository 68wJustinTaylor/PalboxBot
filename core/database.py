"""
Database management for PalboxBot.

Responsible for:
- Opening the SQLite database
- Creating tables
- Returning database connections
"""

from pathlib import Path
import sqlite3

from core.logger import setup_logger

logger = setup_logger()

DATABASE_PATH = Path("data") / "palbox.db"


class DatabaseManager:
    """Handles SQLite database initialization."""

    def __init__(self):
        DATABASE_PATH.parent.mkdir(exist_ok=True)

        self.connection = sqlite3.connect(DATABASE_PATH)

        logger.info("Database connection established.")

    def initialize(self):
        """Create database tables if they do not exist."""

        cursor = self.connection.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS players (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            discord_id INTEGER UNIQUE NOT NULL,
            username TEXT NOT NULL,
            display_name TEXT,
            reputation INTEGER DEFAULT 0,
            created_at TEXT NOT NULL
        );
        """)

        self.connection.commit()

        logger.info("Players table verified.")