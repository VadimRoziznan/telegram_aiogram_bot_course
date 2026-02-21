from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from services.faq_search import find_faq_answer

router = Router()


@router.message(Command("ask"))
async def cmd_ask(message: Message) -> None:
    text = message.text or ""
    # message.text выглядит как "/ask вопрос..."
    parts = text.split(maxsplit=1)

    if len(parts) < 2:
        await message.answer(
            "Задайте вопрос так:\n"
            "/ask как запустить бота\n\n"
            "Я попробую найти ответ в FAQ."
        )
        return

    question = parts[1]
    match = find_faq_answer(question)

    if match is None:
        await message.answer(
            "Похоже, я не нашёл ответа в FAQ.\n"
            "Попробуйте переформулировать вопрос или используйте /help."
        )
        return

    await message.answer(
        "Нашёл в FAQ:\n"
        f"Вопрос: {match.question}\n"
        f"Совпадения: {match.score}\n\n"
        f"Ответ: {match.answer}"
    )