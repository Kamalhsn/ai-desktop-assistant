"""
Centralized logging configuration.

All modules must use this logger.
Direct print() statements are not allowed in core logic.
"""

import logging
from logging.handlers import RotatingFileHandler
from app.config.settings import LOG_DIR, LOG_FILE_NAME, LOG_LEVEL


def setup_logger() -> logging.Logger:
    """
    Configure and return the application logger.
    """
    LOG_DIR.mkdir(exist_ok=True)

    logger = logging.getLogger("ai_desktop_assistant")
    logger.setLevel(LOG_LEVEL)

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    file_handler = RotatingFileHandler(
        LOG_DIR / LOG_FILE_NAME,
        maxBytes=1_000_000,
        backupCount=3,
    )
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger

