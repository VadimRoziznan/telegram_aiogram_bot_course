from aiogram import Router, F
from aiogram.types import CallbackQuery

from keyboards.inline_nav import inline_main_menu, inline_back_to_menu

router = Router()


@router.callback_query(F.data == "nav:menu")
async def nav_menu(callback: CallbackQuery) -> None:
    await callback.answer()
    await callback.message.edit_text(
        "Главное меню (инлайн): выберите раздел 👇",
        reply_markup=inline_main_menu(),
    )


@router.callback_query(F.data == "nav:faq")
async def nav_faq(callback: CallbackQuery) -> None:
    await callback.answer()
    await callback.message.edit_text(
        "FAQ (экран):\n"
        "— /menu открывает reply-меню\n"
        "— /ui открывает инлайн-интерфейс\n"
        "— /help показывает справку\n\n"
        "Нажмите «Назад», чтобы вернуться.",
        reply_markup=inline_back_to_menu(),
    )


@router.callback_query(F.data == "nav:help")
async def nav_help(callback: CallbackQuery) -> None:
    await callback.answer()
    await callback.message.edit_text(
        "Помощь (экран):\n"
        "1) Проверьте, что бот запущен в терминале\n"
        "2) Проверьте токен в .env\n"
        "3) Напишите /start или /menu\n\n"
        "Нажмите «Назад», чтобы вернуться.",
        reply_markup=inline_back_to_menu(),
    )


@router.callback_query(F.data == "nav:about")
async def nav_about(callback: CallbackQuery) -> None:
    await callback.answer()
    await callback.message.edit_text(
        "О боте (экран):\n"
        "Этот бот — учебный проект курса по aiogram v3.\n"
        "Дальше будут сценарии (FSM), SQLite и Docker.\n\n"
        "Нажмите «Назад», чтобы вернуться.",
        reply_markup=inline_back_to_menu(),
    )