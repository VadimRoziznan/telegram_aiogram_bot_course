from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def role_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Инженер", callback_data="profile:role:engineer"),
                InlineKeyboardButton(text="Менеджер", callback_data="profile:role:manager"),
            ],
            [
                InlineKeyboardButton(text="Другое", callback_data="profile:role:other"),
            ],
            [
                InlineKeyboardButton(text="Отмена", callback_data="profile:cancel"),
            ],
        ]
    )


def confirm_kb() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Подтвердить", callback_data="profile:confirm"),
                InlineKeyboardButton(text="🔁 Заполнить заново", callback_data="profile:restart"),
            ],
            [
                InlineKeyboardButton(text="Отмена", callback_data="profile:cancel"),
            ],
        ]
    )