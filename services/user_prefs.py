from storage.settings_repo import get_setting


async def get_user_mode(user_id: int) -> str:
    # short / long
    mode = await get_setting(user_id, "mode", default="short")
    return mode if mode in ("short", "long") else "short"