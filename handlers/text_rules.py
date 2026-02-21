from aiogram import Router, F
from aiogram.types import Message

router = Router()


@router.message(F.text.lower() == "привет")
async def hello(message: Message) -> None:
    await message.answer("Привет! Напиши /menu чтобы посмотреть возможности 🙂")


@router.message(F.text.lower().contains("помо"))
async def help_hint(message: Message) -> None:
    await message.answer("Похоже, вам нужна помощь. Используйте команду /help.")