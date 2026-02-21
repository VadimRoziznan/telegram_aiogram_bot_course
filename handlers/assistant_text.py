from aiogram import Router, F
from aiogram.types import Message

from services.intent_detect import detect_intent
from services.intent_router import handle_intent

from services.template_render import render_template
from services.user_prefs import get_user_mode

router = Router()


@router.message(F.text, ~F.text.startswith("/"), F.text.len() >= 5)
async def assistant_text(message: Message) -> None:
    intent = detect_intent(message.text)
    handled = await handle_intent(intent, message)

    if not handled:
        mode = await get_user_mode(message.from_user.id)
        key = "unknown_long" if mode == "long" else "unknown_short"
        await message.answer(render_template(key))