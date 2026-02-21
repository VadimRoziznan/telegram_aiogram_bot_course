from aiogram import Router, F
from aiogram.types import Message, ReplyKeyboardRemove

from keyboards.menu import main_menu_kb  # наше inline-меню (из модуля 2)

router = Router()


@router.message(F.text == "FAQ")
async def reply_faq(message: Message) -> None:
    await message.answer(
        "FAQ (демо):\n"
        "— /menu открывает меню\n"
        "— /help показывает справку\n"
        "— Кнопки можно нажимать вместо команд"
    )


@router.message(F.text == "Помощь")
async def reply_help(message: Message) -> None:
    await message.answer("Откройте /help или напишите, что именно не получается.")


@router.message(F.text == "О боте")
async def reply_about(message: Message) -> None:
    await message.answer(
        "Я учебный бот.\n"
        "В этом курсе я научусь сценариям (FSM), хранению данных и запуску в Docker."
    )


@router.message(F.text == "Скрыть меню")
async def reply_hide_menu(message: Message) -> None:
    await message.answer(
        "Меню скрыто. Вернуть можно командой /menu",
        reply_markup=ReplyKeyboardRemove(),
    )


@router.message(F.text == "Инлайн-меню")
async def reply_inline_menu(message: Message) -> None:
    # Этот пункт можно добавить позже как кнопку, пока оставим пример
    await message.answer("Инлайн-меню:", reply_markup=main_menu_kb())