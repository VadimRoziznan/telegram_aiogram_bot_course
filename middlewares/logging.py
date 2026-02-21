import logging
from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, Message, CallbackQuery

logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseMiddleware):
    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        # Логируем только то, что нам сейчас важно
        if isinstance(event, Message):
            user = event.from_user
            logger.info(
                "MESSAGE | user_id=%s | username=%s | text=%r",
                user.id if user else None,
                user.username if user else None,
                event.text,
            )

        elif isinstance(event, CallbackQuery):
            user = event.from_user
            logger.info(
                "CALLBACK | user_id=%s | username=%s | data=%r",
                user.id if user else None,
                user.username if user else None,
                event.data,
            )

        # Передаём управление дальше (в хендлер/следующие middleware)
        result = await handler(event, data)
        return result