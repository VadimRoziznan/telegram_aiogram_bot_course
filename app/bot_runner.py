from app.config import settings

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from handlers.routers import setup_routers
from middlewares.logging import LoggingMiddleware
from middlewares.throttling import ThrottlingMiddleware
from middlewares.history import HistoryMiddleware
from middlewares.rate_limit import RateLimitMiddleware

async def run_bot() -> None:
  bot = Bot(token=settings.bot_token)
  dp = Dispatcher(storage=MemoryStorage())

  # Middleware для всех входящих событий
  dp.update.middleware(LoggingMiddleware())
  # dp.message.middleware(ThrottlingMiddleware(min_interval=1.0))
  dp.message.middleware(RateLimitMiddleware())
  dp.message.middleware(HistoryMiddleware())

  dp.include_router(setup_routers())

  await dp.start_polling(bot)