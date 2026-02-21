from services.intents import Intent

# Наборы ключевых слов/подстрок для определения интента
INTENT_KEYWORDS: dict[Intent, list[str]] = {
    Intent.HELP: ["помощь", "помоги", "help", "не работает", "ошибка", "как сделать"],
    Intent.FAQ: ["как", "где", "почему", "что такое", "зачем", "faq"],
    Intent.PROFILE: ["профиль", "кто я", "мои данные", "настрой", "profile", "имя", "роль"],
    Intent.HISTORY: ["истори", "history", "последние", "логи", "лог"],
}