from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message

from services.auth import is_admin
from storage.rate_limit_repo import check_and_increment


class RateLimitMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        if isinstance(event, Message) and event.from_user:
            user_id = event.from_user.id

            # админов не ограничиваем
            if is_admin(user_id):
                return await handler(event, data)

            allowed, retry_after = await check_and_increment(user_id)
            if not allowed:
                await event.answer(
                    f"Слишком много сообщений. Подождите {retry_after} сек. и попробуйте снова."
                )
                return None

        return await handler(event, data)
    