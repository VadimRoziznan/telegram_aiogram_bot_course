import asyncio
import logging

from app.config import settings
from services.self_check import validate_settings
from storage.db import init_db
from app.bot_runner import run_bot


async def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    validate_settings()

    logging.getLogger(__name__).info(
        "Starting bot | env=%s | admins=%s | sqlite=%s",
        settings.app_env,
        settings.admin_ids,
        settings.sqlite_path,
    )

    await init_db()
    await run_bot()

if __name__ == "__main__":
    asyncio.run(main())