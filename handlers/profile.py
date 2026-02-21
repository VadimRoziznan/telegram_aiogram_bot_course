from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery

from aiogram.fsm.context import FSMContext

from states.profile import ProfileSetup
from keyboards.profile import role_kb, confirm_kb

from storage.users_repo import upsert_user_profile
from services.models import UserProfile


router = Router()


@router.message(Command("profile"))
async def cmd_profile(message: Message, state: FSMContext) -> None:
    await state.clear()
    await state.set_state(ProfileSetup.waiting_name)
    await message.answer("Давайте настроим профиль. Как вас зовут? (только текст)")


@router.message(Command("cancel"))
async def cmd_cancel(message: Message, state: FSMContext) -> None:
    await state.clear()
    await message.answer("Сценарий отменён. Запустить заново: /profile")


@router.message(ProfileSetup.waiting_name)
async def profile_name(message: Message, state: FSMContext) -> None:
    name = (message.text or "").strip()

    if len(name) < 2:
        await message.answer("Имя слишком короткое. Введите имя ещё раз:")
        return

    await state.update_data(name=name)
    await state.set_state(ProfileSetup.waiting_role)

    await message.answer("Выберите вашу роль:", reply_markup=role_kb())


@router.callback_query(F.data.startswith("profile:role:"), ProfileSetup.waiting_role)
async def profile_role(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()

    role_code = callback.data.split(":")[-1]  # engineer/manager/other
    await state.update_data(role=role_code)

    data = await state.get_data()
    name = data.get("name")
    role = data.get("role")

    await state.set_state(ProfileSetup.confirm)

    await callback.message.edit_text(
        f"Проверьте данные профиля:\n\n"
        f"Имя: {name}\n"
        f"Роль: {role}\n\n"
        f"Подтвердить?",
        reply_markup=confirm_kb(),
    )


@router.callback_query(F.data == "profile:confirm", ProfileSetup.confirm)
async def profile_confirm(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()

    data = await state.get_data()
    await state.clear()

    profile = UserProfile(
        user_id=callback.from_user.id,
        name=data.get("name"),
        role=data.get("role"),
    )

    await upsert_user_profile(profile)

    await callback.message.edit_text(
        "Профиль сохранён в SQLite ✅\n\n"
        f"Имя: {profile.name}\n"
        f"Роль: {profile.role}\n\n"
        "Проверить можно командой /me.\n"
        "Теперь данные сохраняются между перезапусками бота."
    )


@router.callback_query(F.data == "profile:restart")
async def profile_restart(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()
    await state.clear()
    await state.set_state(ProfileSetup.waiting_name)
    await callback.message.edit_text("Ок, заполним заново. Как вас зовут? (только текст)")


@router.callback_query(F.data == "profile:cancel")
async def profile_cancel_inline(callback: CallbackQuery, state: FSMContext) -> None:
    await callback.answer()
    await state.clear()
    await callback.message.edit_text("Сценарий отменён. Запустить заново: /profile")