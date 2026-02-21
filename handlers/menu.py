from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from keyboards.reply_menu import reply_menu_kb

router = Router()


@router.message(Command("menu"))
async def cmd_menu(message: Message) -> None:
    await message.answer(
        "Открыл меню. Нажимайте кнопки снизу 👇",
        reply_markup=reply_menu_kb(),
    )