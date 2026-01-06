"""
Rule-based intent classifier with proper priority ordering.
"""

from app.nlp.intent_schema import Intent
from app.config.constants import (
    INTENT_EXIT,
    INTENT_OPEN_APP,
    INTENT_OPEN_LAST,
    INTENT_CLOSE_LAST,
    INTENT_UNKNOWN,
)


def classify_intent(command: str) -> Intent:
    command = command.strip().lower()

    if command == "exit":
        return Intent(INTENT_EXIT, {}, 1.0)

    if command in {"open it", "open it again"}:
        return Intent(INTENT_OPEN_LAST, {}, 0.9)

    if command in {"close it", "close app"}:
        return Intent(INTENT_CLOSE_LAST, {}, 0.9)

    if command.startswith("open "):
        app_name = command.replace("open ", "", 1).strip()
        return Intent(INTENT_OPEN_APP, {"app_name": app_name}, 0.8)

    return Intent(INTENT_UNKNOWN, {"raw_command": command}, 0.0)
