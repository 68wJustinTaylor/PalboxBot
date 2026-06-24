import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    BOT_NAME: str = "PalboxBot"
    VERSION: str = "0.2.0"
    COMMAND_PREFIX: str = "."
    EMBED_COLOR: int = 0x00BFFF

    DISCORD_TOKEN: str | None = os.getenv("DISCORD_TOKEN")


settings = Settings()