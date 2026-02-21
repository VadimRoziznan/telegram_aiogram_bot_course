from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("help"))
async def cmd_help(message: Message) -> None:
    await message.answer(
        "Справка:\n"
        "/start — старт\n"
        "/help — помощь\n\n"
        "Пока я простой демо-бот. Дальше в курсе у меня появится меню, кнопки и сценарии."
    )