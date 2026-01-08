"""
File Explorer tool.

Handles safe directory opening and file searching.
"""

import os
import subprocess
from pathlib import Path
from app.utils.logger import setup_logger


class FileExplorer:
    def __init__(self) -> None:
        self.logger = setup_logger()
        self.home = Path.home()

        self.common_dirs = {
            "downloads": self.home / "Downloads",
            "documents": self.home / "Documents",
            "desktop": self.home / "Desktop",
            "pictures": self.home / "Pictures",
            "videos": self.home / "Videos",
        }

    def open_directory(self, name: str) -> bool:
        key = name.lower().strip()

        if key not in self.common_dirs:
            print(f"Directory '{name}' is not supported.")
            return False

        path = self.common_dirs[key]

        if not path.exists():
            print(f"Directory '{name}' does not exist.")
            return False

        self.logger.info(f"Opening directory: {path}")
        subprocess.Popen(f'explorer "{path}"')
        print(f"{name} opened.")
        return True

    def search_files(self, query: str, extension: str | None = None) -> list[Path]:
        results = []

        self.logger.info(f"Searching files: query='{query}', extension='{extension}'")

        for root, _, files in os.walk(self.home):
            for file in files:
                if query.lower() in file.lower():
                    if extension and not file.lower().endswith(extension.lower()):
                        continue
                    results.append(Path(root) / file)

            # Safety: don’t crawl entire disk endlessly
            if len(results) >= 20:
                break

        return results
