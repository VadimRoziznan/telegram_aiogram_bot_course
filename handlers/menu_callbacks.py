from aiogram import Router, F
from aiogram.types import CallbackQuery

from keyboards.menu import main_menu_kb

router = Router()


@router.callback_query(F.data == "menu:faq")
async def cb_faq(callback: CallbackQuery) -> None:
    await callback.answer()
    await callback.message.edit_text(
        "FAQ (демо):\n"
        "— Как запустить бота? Напишите /start\n"
        "— Где меню? Напишите /menu\n\n"
        "Нажмите кнопку ниже, чтобы выбрать другой раздел.",
        reply_markup=main_menu_kb(),
    )


@router.callback_query(F.data == "menu:help")
async def cb_help(callback: CallbackQuery) -> None:
    await callback.answer()
    await callback.message.answer(
        "Помощь:\n"
        "/start — старт\n"
        "/help — справка\n"
        "/menu — меню\n"
    )


@router.callback_query(F.data == "menu:about")
async def cb_about(callback: CallbackQuery) -> None:
    await callback.answer()
    await callback.message.answer(
        "Я учебный бот из курса по aiogram v3.\n"
        "Дальше мы добавим сценарии (FSM), хранилище и Docker."
    )