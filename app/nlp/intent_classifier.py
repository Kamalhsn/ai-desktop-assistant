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

    return Intent(
        name="UNKNOWN",
        parameters={"raw_command": command},
        confidence=0.0
    )
