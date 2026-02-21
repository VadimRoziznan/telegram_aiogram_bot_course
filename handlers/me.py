from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from storage.users_repo import get_user_profile

router = Router()


@router.message(Command("me"))
async def cmd_me(message: Message) -> None:
    user_id = message.from_user.id
    profile = await get_user_profile(user_id)

    if profile is None or (profile.name is None and profile.role is None):
        await message.answer("Профиль не найден. Заполните профиль командой /profile.")
        return

    await message.answer(
        "Ваш профиль (SQLite):\n"
        f"Имя: {profile.name}\n"
        f"Роль: {profile.role}"
    )