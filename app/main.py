"""
Application entry point.
Orchestrates input, intent detection, and execution.
"""

from app.utils.logger import setup_logger
from app.nlp.intent_classifier import classify_intent
from app.execution.executor import CommandExecutor


def main() -> None:
    logger = setup_logger()
    executor = CommandExecutor()

    logger.info("Application starting...")
    logger.info("Entering command loop.")

    running = True

    while running:
        try:
            command = input(">> ").strip()

            if not command:
                continue

            intent = classify_intent(command)
            logger.info(f"Intent detected: {intent.name}")

            running = executor.execute(intent)

        except KeyboardInterrupt:
            logger.info("Keyboard interrupt received.")
            running = False
        except Exception as exc:
            logger.exception(f"Unhandled exception: {exc}")

    logger.info("Application shutting down.")


if __name__ == "__main__":
    main()
