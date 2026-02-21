from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def inline_main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="FAQ", callback_data="nav:faq"),
                InlineKeyboardButton(text="Помощь", callback_data="nav:help"),
            ],
            [
                InlineKeyboardButton(text="О боте", callback_data="nav:about"),
            ],
        ]
    )


def inline_back_to_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="⬅️ Назад в меню", callback_data="nav:menu")]
        ]
    )