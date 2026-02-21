from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from app.config import settings
from storage.history_repo import get_last_history, clear_history

router = Router()


@router.message(Command("history"))
async def cmd_history(message: Message) -> None:
    user_id = message.from_user.id

    rows = await get_last_history(user_id=user_id, limit=settings.history_limit)

    if not rows:
        await message.answer("История пуста.")
        return

    # rows: [(created_at, kind, text), ...] (в обратном порядке по id)
    lines = []
    for created_at, kind, text in rows:
        # укоротим текст, чтобы не было гигантских сообщений
        short = text if len(text) <= 80 else text[:80] + "…"
        lines.append(f"{created_at} | {kind} | {short}")

    await message.answer("Последние записи:\n\n" + "\n".join(lines))


@router.message(Command("clear_history"))
async def cmd_clear_history(message: Message) -> None:
    user_id = message.from_user.id
    await clear_history(user_id)
    await message.answer("История очищена.")