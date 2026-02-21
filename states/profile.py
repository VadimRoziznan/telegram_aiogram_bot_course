from aiogram.fsm.state import StatesGroup, State


class ProfileSetup(StatesGroup):
    waiting_name = State()
    waiting_role = State()
    confirm = State()