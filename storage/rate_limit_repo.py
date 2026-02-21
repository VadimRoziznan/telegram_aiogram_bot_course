import time

import aiosqlite

from app.config import settings


async def check_and_increment(user_id: int) -> tuple[bool, int]:
    """
    Возвращает:
    - allowed: bool (можно ли обрабатывать сообщение)
    - retry_after: int (через сколько секунд можно снова, если нельзя)
    """
    now = int(time.time())
    window = settings.rate_limit_window_seconds
    max_messages = settings.rate_limit_max_messages

    async with aiosqlite.connect(settings.sqlite_path) as db:
        async with db.execute(
            "SELECT window_start, count FROM rate_limits WHERE user_id = ?",
            (user_id,),
        ) as cursor:
            row = await cursor.fetchone()

        if row is None:
            # первое сообщение — создаём запись
            await db.execute(
                "INSERT INTO rate_limits (user_id, window_start, count) VALUES (?, ?, ?)",
                (user_id, now, 1),
            )
            await db.commit()
            return True, 0

        window_start, count = row
        # если окно истекло — сбрасываем
        if now - window_start >= window:
            await db.execute(
                "UPDATE rate_limits SET window_start=?, count=? WHERE user_id=?",
                (now, 1, user_id),
            )
            await db.commit()
            return True, 0

        # окно ещё идёт — увеличиваем счётчик
        new_count = count + 1
        await db.execute(
            "UPDATE rate_limits SET count=? WHERE user_id=?",
            (new_count, user_id),
        )
        await db.commit()

        if new_count > max_messages:
            retry_after = window - (now - window_start)
            if retry_after < 0:
                retry_after = 0
            return False, retry_after

        return True, 0