"""
Command execution layer.
Responsible for executing resolved intents.
"""

from app.nlp.intent_schema import Intent
from app.utils.logger import setup_logger


class CommandExecutor:
    def __init__(self) -> None:
        self.logger = setup_logger()

    def execute(self, intent: Intent) -> bool:
        """
        Execute the given intent.
        Returns False if the application should stop.
        """

        self.logger.info(f"Executing intent: {intent.name}")

        if intent.name == "EXIT":
            self.logger.info("Exit intent handled by executor.")
            return False

        if intent.name == "UNKNOWN":
            self.logger.info(
                f"Unknown intent received: {intent.parameters.get('raw_command')}"
            )
            print("Unsupported command.")
            return True

        self.logger.warning(f"No executor implemented for intent: {intent.name}")
        print("Unhandled command.")
        return True
