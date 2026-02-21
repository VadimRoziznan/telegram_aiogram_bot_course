from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def main_menu_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="FAQ", callback_data="menu:faq"),
                InlineKeyboardButton(text="Помощь", callback_data="menu:help"),
            ],
            [
                InlineKeyboardButton(text="О боте", callback_data="menu:about"),
            ],
        ]
    )