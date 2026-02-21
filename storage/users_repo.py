from typing import Optional

import aiosqlite

from app.config import settings
from services.models import UserProfile


async def upsert_user_profile(profile: UserProfile) -> None:
    async with aiosqlite.connect(settings.sqlite_path) as db:
        await db.execute(
            """
            INSERT INTO users (user_id, name, role)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id) DO UPDATE SET
                name=excluded.name,
                role=excluded.role
            """,
            (profile.user_id, profile.name, profile.role),
        )
        await db.commit()


async def get_user_profile(user_id: int) -> Optional[UserProfile]:
    async with aiosqlite.connect(settings.sqlite_path) as db:
        async with db.execute(
            "SELECT user_id, name, role FROM users WHERE user_id = ?",
            (user_id,),
        ) as cursor:
            row = await cursor.fetchone()

    if row is None:
        return None

    return UserProfile(user_id=row[0], name=row[1], role=row[2])