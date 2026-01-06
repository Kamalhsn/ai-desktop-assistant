"""
Application entry point.
Implements the main command loop.
"""

from app.utils.logger import setup_logger


def main() -> None:
    logger = setup_logger()
    logger.info("Application starting...")

    logger.info("Entering command loop.")
    running = True

    while running:
        try:
            command = input(">> ").strip().lower()

            if not command:
                continue

            if command == "exit":
                logger.info("Exit command received.")
                running = False
            else:
                logger.info(f"Unknown command received: {command}")
                print("Unsupported command.")

        except KeyboardInterrupt:
            logger.info("Keyboard interrupt received.")
            running = False
        except Exception as exc:
            logger.exception(f"Unhandled exception: {exc}")

    logger.info("Application shutting down.")


if __name__ == "__main__":
    main()
