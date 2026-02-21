from datetime import datetime, timezone
from typing import List, Tuple

import aiosqlite

from app.config import settings


async def add_history_message(user_id: int, text: str, kind: str = "message") -> None:
    created_at = datetime.now(timezone.utc).isoformat()

    async with aiosqlite.connect(settings.sqlite_path) as db:
        await db.execute(
            """
            INSERT INTO history (user_id, created_at, kind, text)
            VALUES (?, ?, ?, ?)
            """,
            (user_id, created_at, kind, text),
        )
        await db.commit()


async def get_last_history(user_id: int, limit: int) -> List[Tuple[str, str, str]]:
    """
    Возвращает список записей: (created_at, kind, text)
    """
    async with aiosqlite.connect(settings.sqlite_path) as db:
        async with db.execute(
            """
            SELECT created_at, kind, COALESCE(text, '')
            FROM history
            WHERE user_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (user_id, limit),
        ) as cursor:
            rows = await cursor.fetchall()

    return rows


async def clear_history(user_id: int) -> None:
    async with aiosqlite.connect(settings.sqlite_path) as db:
        await db.execute("DELETE FROM history WHERE user_id = ?", (user_id,))
        await db.commit()