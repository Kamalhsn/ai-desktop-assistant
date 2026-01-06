"""
Rule-based intent classifier with proper priority ordering.
"""

from app.nlp.intent_schema import Intent


def classify_intent(command: str) -> Intent:
    command = command.strip().lower()

    # --- High priority: exact commands ---
    if command == "exit":
        return Intent(name="EXIT", parameters={}, confidence=1.0)

    if command in {"open it again", "open it"}:
        return Intent(
            name="OPEN_LAST_APPLICATION",
            parameters={},
            confidence=0.9
        )

    if command in {"close it", "close app"}:
        return Intent(
            name="CLOSE_LAST_APPLICATION",
            parameters={},
            confidence=0.9
        )

    # --- General pattern: open <application> ---
    if command.startswith("open "):
        app_name = command.replace("open ", "", 1).strip()
        return Intent(
            name="OPEN_APPLICATION",
            parameters={"app_name": app_name},
            confidence=0.8
        )

    return Intent(
        name="UNKNOWN",
        parameters={"raw_command": command},
        confidence=0.0
    )
