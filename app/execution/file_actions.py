"""
File actions based on session memory.
"""

import subprocess
from pathlib import Path
from app.utils.logger import setup_logger


class FileActions:
    def __init__(self) -> None:
        self.logger = setup_logger()

    def open_file(self, path: Path) -> None:
        try:
            self.logger.info(f"Opening file: {path}")
            subprocess.Popen(f'explorer "{path}"')
            print(f"Opened file: {path.name}")
        except Exception as exc:
            self.logger.exception(f"Failed to open file: {exc}")
            print("Failed to open file.")
