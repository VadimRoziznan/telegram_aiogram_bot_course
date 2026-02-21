from app.config import settings


def validate_settings() -> None:
    # Минимальная проверка токена (очень грубо, но лучше чем ничего)
    if not settings.bot_token or ":" not in settings.bot_token:
        raise ValueError("BOT_TOKEN looks invalid. Check .env")

    if settings.history_limit <= 0:
        raise ValueError("HISTORY_LIMIT must be > 0")

    if settings.rate_limit_window_seconds <= 0:
        raise ValueError("RATE_LIMIT_WINDOW_SECONDS must be > 0")

    if settings.rate_limit_max_messages <= 0:
        raise ValueError("RATE_LIMIT_MAX_MESSAGES must be > 0")