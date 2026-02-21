from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def faq_page_kb(page: int, total_pages: int) -> InlineKeyboardMarkup:
    prev_page = max(page - 1, 0)
    next_page = min(page + 1, total_pages - 1)

    # Если страниц всего 1, кнопки всё равно можно показать, но они будут вести на ту же страницу
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="⬅️", callback_data=f"faq:page:{prev_page}"),
                InlineKeyboardButton(text=f"{page+1}/{total_pages}", callback_data="faq:noop"),
                InlineKeyboardButton(text="➡️", callback_data=f"faq:page:{next_page}"),
            ],
            [
                InlineKeyboardButton(text="⬅️ Назад в меню", callback_data="nav:menu"),
            ],
        ]
    )