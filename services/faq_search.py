from dataclasses import dataclass
from typing import Optional

from services.faq_kb import FAQ_KB
from services.text_normalize import tokenize, normalize_text


@dataclass
class FaqMatch:
    question: str
    answer: str
    score: int


def find_faq_answer(user_text: str, min_score: int = 2) -> Optional[FaqMatch]:
    """
    Ищем лучший FAQ-ответ по совпадению токенов.
    min_score — минимальное число совпавших слов, чтобы считать ответ релевантным.
    """
    user_tokens = set(tokenize(user_text))
    if not user_tokens:
        return None

    best: Optional[FaqMatch] = None

    for q, a in FAQ_KB.items():
        q_tokens = set(tokenize(q))
        score = len(user_tokens & q_tokens)

        if best is None or score > best.score:
            best = FaqMatch(question=q, answer=a, score=score)

    if best is None or best.score < min_score:
        return None

    return best