from enum import Enum


class Intent(str, Enum):
    HELP = "help"
    FAQ = "faq"
    PROFILE = "profile"
    HISTORY = "history"
    UNKNOWN = "unknown"