from typing import Dict, Optional

from services.models import UserProfile


class InMemoryUserStore:
    def __init__(self) -> None:
        self._users: Dict[int, UserProfile] = {}

    def get_user(self, user_id: int) -> Optional[UserProfile]:
        return self._users.get(user_id)

    def upsert_user(self, user: UserProfile) -> None:
        self._users[user.user_id] = user

    def set_setting(self, user_id: int, key: str, value: str) -> None:
        user = self._users.get(user_id)
        if user is None:
            user = UserProfile(user_id=user_id)
            self._users[user_id] = user
        user.settings[key] = value

    def get_setting(self, user_id: int, key: str, default: str | None = None) -> str | None:
        user = self._users.get(user_id)
        if user is None:
            return default
        return user.settings.get(key, default)


# Глобальный объект хранилища для учебного проекта
user_store = InMemoryUserStore()