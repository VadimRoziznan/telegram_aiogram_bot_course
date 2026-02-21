from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def reply_menu_kb() -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="FAQ"), KeyboardButton(text="Помощь")],
            [KeyboardButton(text="О боте")],
            [KeyboardButton(text="Скрыть меню")],
        ],
        resize_keyboard=True,
        input_field_placeholder="Выберите действие…",
    )