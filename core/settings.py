import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    BOT_NAME: str = "PalboxBot"
    VERSION: str = "0.2.0"
    COMMAND_PREFIX: str = "."
    EMBED_COLOR: int = 0x00BFFF

    DISCORD_TOKEN: str | None = os.getenv("DISCORD_TOKEN")

    NEW_ARRIVAL_ROLE_ID: int = int(os.getenv("NEW_ARRIVAL_ROLE_ID"))
    SETTLER_ROLE_ID: int = int(os.getenv("SETTLER_ROLE_ID"))
    WELCOME_CHANNEL_ID: int = int(os.getenv("WELCOME_CHANNEL_ID"))
    RULES_CHANNEL_ID: int = int(os.getenv("RULES_CHANNEL_ID"))
    RULES_MESSAGE_ID: int = int(os.getenv("RULES_MESSAGE_ID"))
    RULES_REACTION: str = os.getenv("RULES_REACTION", "✅")    

settings = Settings()