from services.intents import Intent
from services.intent_rules import INTENT_KEYWORDS
from services.text_normalize import normalize_text


# Приоритеты: если совпало несколько интентов, выберем более “конкретный”
INTENT_PRIORITY: list[Intent] = [
    Intent.HISTORY,
    Intent.PROFILE,
    Intent.HELP,
    Intent.FAQ,
]


def detect_intent(text: str) -> Intent:
    t = normalize_text(text)

    matched: set[Intent] = set()
    for intent, keywords in INTENT_KEYWORDS.items():
        for kw in keywords:
            if kw in t:
                matched.add(intent)
                break

    for intent in INTENT_PRIORITY:
        if intent in matched:
            return intent

    return Intent.UNKNOWN