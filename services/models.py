from dataclasses import dataclass, field
from typing import Dict, Optional


@dataclass
class UserProfile:
    user_id: int
    name: Optional[str] = None
    role: Optional[str] = None
    settings: Dict[str, str] = field(default_factory=dict)