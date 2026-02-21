import re


def normalize_text(text: str) -> str:
    text = text.lower().strip()
    # Оставляем буквы/цифры/пробелы, остальное заменяем на пробел
    text = re.sub(r"[^a-zа-я0-9\s]", " ", text, flags=re.IGNORECASE)
    text = re.sub(r"\s+", " ", text)
    return text


def tokenize(text: str) -> list[str]:
    text = normalize_text(text)
    # Очень простая токенизация по пробелам
    tokens = [t for t in text.split(" ") if t]
    return tokens