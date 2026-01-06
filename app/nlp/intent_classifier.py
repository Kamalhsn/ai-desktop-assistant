"""
Rule-based intent classifier.
Deterministic and predictable by design.
"""

from app.nlp.intent_schema import Intent


def classify_intent(command: str) -> Intent:
    """
    Classify a text command into an Intent.
    """

    command = command.strip().lower()

    if command == "exit":
        return Intent(
            name="EXIT",
            parameters={},
            confidence=1.0
        )

    if command.startswith("open "):
        app_name = command.replace("open ", "", 1).strip()
        if app_name:
            return Intent(
                name="OPEN_APPLICATION",
                parameters={"app_name": app_name},
                confidence=0.9
            )

    return Intent(
        name="UNKNOWN",
        parameters={"raw_command": command},
        confidence=0.0
    )
