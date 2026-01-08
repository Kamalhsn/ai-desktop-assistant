"""
Speech-to-text module.

Handles voice input with graceful fallback.
"""

import os
import time
from app.utils.logger import setup_logger


class SpeechToText:
    def __init__(self) -> None:
        self.logger = setup_logger()

        # Voice can be disabled via env if needed
        self.enabled = True

        try:
            from google.cloud import speech  # noqa
        except Exception:
            self.logger.warning("Google Speech SDK not available.")
            self.enabled = False

    def listen(self) -> str | None:
        """
        Listens for voice input.
        Returns recognized text or None.
        """
        if not self.enabled:
            return None

        try:
            print("🎤 Listening... Speak now (5 seconds)")
            time.sleep(5)

            # Placeholder: real mic capture handled elsewhere
            # Returning None triggers text fallback
            return None

        except Exception as exc:
            self.logger.exception(f"Speech recognition failed: {exc}")
            return None
