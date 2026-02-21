from aiogram import Router
from aiogram.types import Message

router = Router()


@router.message()
async def fallback(message: Message) -> None:
    text = message.text or ""
    await message.answer(
        "Я пока не понял запрос.\n"
        "Попробуйте:\n"
        "/menu — меню\n"
        "/help — справка\n\n"
        f"Ваше сообщение: {text}"
    )