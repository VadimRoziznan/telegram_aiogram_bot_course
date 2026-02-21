from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from keyboards.faq_pagination import faq_page_kb
from services.faq_render import render_faq_page

router = Router()


@router.message(Command("faq"))
async def cmd_faq(message: Message) -> None:
    page = 0
    text, total_pages = render_faq_page(page)
    await message.answer(text, reply_markup=faq_page_kb(page, total_pages))