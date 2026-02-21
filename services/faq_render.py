from services.faq_data import FAQ_ITEMS


def render_faq_page(page: int) -> tuple[str, int]:
    """
    Возвращает:
    - текст страницы
    - total_pages
    """
    total_pages = max(len(FAQ_ITEMS), 1)

    # page безопасно ограничиваем границами
    page = max(0, min(page, total_pages - 1))

    item = FAQ_ITEMS[page]
    text = (
        f"FAQ — страница {page+1}/{total_pages}\n\n"
        f"{item}\n\n"
        "Используйте кнопки ⬅️ ➡️ для переключения."
    )
    return text, total_pages