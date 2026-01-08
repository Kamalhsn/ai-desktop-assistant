"""
File-related actions (open, future: delete, move, etc.)
"""

from pathlib import Path
import os
from app.utils.logger import setup_logger


class FileActions:
    def __init__(self) -> None:
        self.logger = setup_logger()

    def open_file(self, path) -> None:
        try:
            path = Path(path)  # ✅ normalize always
            self.logger.info(f"Opening file: {path}")
            os.startfile(path)
            print(f"Opened file: {path.name}")
        except Exception as exc:
            self.logger.error(f"Failed to open file: {exc}")
            print("Failed to open file.")
