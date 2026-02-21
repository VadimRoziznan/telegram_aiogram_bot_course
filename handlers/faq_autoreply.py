from aiogram import Router, F
from aiogram.types import Message

from services.faq_search import find_faq_answer

router = Router()


@router.message(F.text.len() >= 8)  # чтобы не реагировать на "ок", "да", "нет"
async def faq_autoreply(message: Message) -> None:
    match = find_faq_answer(message.text, min_score=2)
    if match is None:
        return  # не отвечаем, пусть обработают другие хендлеры (или fallback)

    await message.answer(f"Похоже на вопрос из FAQ:\n\n{match.answer}")