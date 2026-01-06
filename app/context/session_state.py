"""
Session-level context storage.
Maintains short-term memory for follow-up commands.
"""

from typing import Optional


class SessionState:
    def __init__(self) -> None:
        self.last_opened_app: Optional[str] = None

    def set_last_app(self, app_name: str) -> None:
        self.last_opened_app = app_name

    def clear_last_app(self) -> None:
        self.last_opened_app = None

    def get_last_app(self) -> Optional[str]:
        return self.last_opened_app
