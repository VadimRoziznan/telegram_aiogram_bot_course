from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from keyboards.inline_nav import inline_main_menu

router = Router()


@router.message(Command("ui"))
async def cmd_ui(message: Message) -> None:
    await message.answer(
        "Главное меню (инлайн): выберите раздел 👇",
        reply_markup=inline_main_menu(),
    )