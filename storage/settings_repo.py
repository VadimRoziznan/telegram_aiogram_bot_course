from typing import Optional

import aiosqlite

from app.config import settings


async def set_setting(user_id: int, key: str, value: str) -> None:
    async with aiosqlite.connect(settings.sqlite_path) as db:
        await db.execute(
            """
            INSERT INTO user_settings (user_id, key, value)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id, key) DO UPDATE SET
                value=excluded.value
            """,
            (user_id, key, value),
        )
        await db.commit()


async def get_setting(user_id: int, key: str, default: str | None = None) -> str | None:
    async with aiosqlite.connect(settings.sqlite_path) as db:
        async with db.execute(
            "SELECT value FROM user_settings WHERE user_id=? AND key=?",
            (user_id, key),
        ) as cursor:
            row = await cursor.fetchone()

    if row is None:
        return default
    return row[0]