from aiogram import Router, F
from aiogram.types import CallbackQuery

from keyboards.faq_pagination import faq_page_kb
from services.faq_render import render_faq_page

router = Router()


@router.callback_query(F.data.startswith("faq:page:"))
async def faq_page(callback: CallbackQuery) -> None:
    await callback.answer()

    # Парсим номер страницы из callback_data вида "faq:page:3"
    page_str = callback.data.split(":")[-1]
    page = int(page_str)

    text, total_pages = render_faq_page(page)
    await callback.message.edit_text(text, reply_markup=faq_page_kb(page, total_pages))


@router.callback_query(F.data == "faq:noop")
async def faq_noop(callback: CallbackQuery) -> None:
    # Можно просто подтверждать нажатие без действий
    await callback.answer()