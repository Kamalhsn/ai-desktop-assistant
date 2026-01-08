"""
Session memory.

Stores short-term context for follow-up commands.
"""

from pathlib import Path
from typing import List


class SessionMemory:
    def __init__(self) -> None:
        self.last_opened_app: str | None = None
        self.last_opened_directory: str | None = None
        self.last_search_results: List[Path] = []

    def set_last_app(self, app_name: str) -> None:
        self.last_opened_app = app_name

    def set_last_directory(self, directory: str) -> None:
        self.last_opened_directory = directory

    def set_search_results(self, results: List[Path]) -> None:
        self.last_search_results = results

    def get_file_by_index(self, index: int) -> Path | None:
        if 0 <= index < len(self.last_search_results):
            return self.last_search_results[index]
        return None
