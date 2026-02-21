from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from storage.settings_repo import get_setting, set_setting

router = Router()


@router.message(Command("mode"))
async def cmd_mode(message: Message) -> None:
    user_id = message.from_user.id
    current = await get_setting(user_id, "mode", default="short")
    new_mode = "long" if current == "short" else "short"

    await set_setting(user_id, "mode", new_mode)
    await message.answer(f"Режим ответов переключён: {new_mode} (SQLite)")