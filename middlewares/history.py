from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message

from storage.history_repo import add_history_message


class HistoryMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        if isinstance(event, Message) and event.from_user:
            # Записываем только текст (упрощённо)
            if event.text:
                await add_history_message(user_id=event.from_user.id, text=event.text, kind="message")

        return await handler(event, data)