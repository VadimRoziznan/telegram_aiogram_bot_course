from aiogram.types import Message

from app.config import settings
from services.intents import Intent
from services.faq_search import find_faq_answer
from services.template_render import render_template
from services.user_prefs import get_user_mode

from storage.history_repo import get_last_history
from storage.users_repo import get_user_profile


async def handle_intent(intent: Intent, message: Message) -> bool:
    user_id = message.from_user.id
    mode = await get_user_mode(user_id)

    if intent == Intent.HELP:
        key = "help_long" if mode == "long" else "help_short"
        await message.answer(render_template(key))
        return True

    if intent == Intent.FAQ:
        match = find_faq_answer(message.text or "", min_score=2)
        if match is None:
            await message.answer(render_template("faq_not_found"))
            return True
        await message.answer(render_template("faq_answer", answer=match.answer))
        return True

    if intent == Intent.PROFILE:
        profile = await get_user_profile(user_id)
        if profile is None:
            await message.answer(render_template("profile_not_found"))
            return True

        await message.answer(
            render_template(
                "profile_show",
                name=profile.name or "-",
                role=profile.role or "-",
            )
        )
        return True

    if intent == Intent.HISTORY:
        rows = await get_last_history(user_id, limit=min(settings.history_limit, 10))
        if not rows:
            await message.answer("История пуста.")
            return True

        lines = []
        for created_at, kind, text in rows:
            short = text if len(text) <= 60 else text[:60] + "…"
            lines.append(f"{created_at} | {short}")

        await message.answer("Последние записи:\n\n" + "\n".join(lines))
        return True

    return False