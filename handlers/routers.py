from aiogram import Router

from handlers.start import router as start_router
from handlers.help import router as help_router
from handlers.menu import router as menu_router
from handlers.menu_callbacks import router as menu_callbacks_router
from handlers.text_rules import router as text_rules_router
from handlers.reply_menu import router as reply_menu_router
from handlers.ui import router as ui_router
from handlers.ui_callbacks import router as ui_callbacks_router
from handlers.faq import router as faq_router
from handlers.faq_callbacks import router as faq_callbacks_router
from handlers.profile import router as profile_router
from handlers.me import router as me_router
from handlers.settings import router as settings_router
from handlers.history import router as history_router
from handlers.ask import router as ask_router
from handlers.faq_autoreply import router as faq_autoreply_router
from handlers.assistant_text import router as assistant_text_router

from handlers.echo import router as echo_router



def setup_routers() -> Router:
    router = Router()

    # Важно: порядок имеет значение.
    # Сначала — конкретные хендлеры (/start, /help),
    # потом — общий “echo”, который ловит всё.
    router.include_router(start_router)
    router.include_router(help_router)
    router.include_router(menu_router)
    router.include_router(ui_router)
    router.include_router(faq_router)
    router.include_router(profile_router)
    router.include_router(me_router)
    router.include_router(history_router)
    router.include_router(ask_router)
    # router.include_router(faq_autoreply_router) т.к. FAQ уже обрабатывается интентом, а там уже есть логика по поиску в FAQ и ответу. Если включать оба, то будет двойной ответ на вопросы из FAQ.

    # Ассистент — отдельным роутером, так как там свои правила и логика (intent detect + intent router)
    router.include_router(assistant_text_router)

    # Колбеки — отдельными роутерами, так как они “невидимы” для текстовых правил и могут быть сложными.
    router.include_router(ui_callbacks_router)
    router.include_router(faq_callbacks_router)
    # Настройки — отдельным роутером, так как может быть много разных команд и колбеков, связанных с настройками.
    router.include_router(settings_router)
    # Старые menu callbacks
    # router.include_router(menu_callbacks_router)
    # Кнопки снизу
    router.include_router(reply_menu_router)

    # Текстовые правила
    router.include_router(text_rules_router)
    

    # “Ловит всё” — всегда последним(fallback): 
    router.include_router(echo_router)

    return router