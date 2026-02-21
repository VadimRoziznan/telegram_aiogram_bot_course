import time
from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message


class ThrottlingMiddleware(BaseMiddleware):
    def __init__(self, min_interval: float = 1.0) -> None:
        self.min_interval = min_interval
        self._last_time_by_user: dict[int, float] = {}

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        # Ограничиваем только текстовые сообщения (для простоты)
        if isinstance(event, Message) and event.from_user:
            user_id = event.from_user.id
            now = time.monotonic()

            last_time = self._last_time_by_user.get(user_id, 0.0)
            if now - last_time < self.min_interval:
                # Не передаём дальше в хендлер
                await event.answer("Слишком быстро. Подождите немного и попробуйте ещё раз.")
                return None

            self._last_time_by_user[user_id] = now

        return await handler(event, data)