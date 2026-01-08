"""
Session-level memory for contextual follow-up commands.
"""

from typing import List, Optional
from pathlib import Path


class SessionMemory:
    def __init__(self) -> None:
        self.last_app: Optional[str] = None

        # ---- Context tracking ----
        self.last_context_type: Optional[str] = None  # "search" | "directory"

        # ---- Search context ----
        self.last_search_results: List[str] = []

        # ---- Directory context ----
        self.last_directory: Optional[Path] = None

    # ---- App memory ----
    def set_last_app(self, app: str) -> None:
        self.last_app = app

    # ---- Search memory ----
    def set_search_results(self, results: List[str]) -> None:
        self.last_context_type = "search"
        self.last_search_results = results

    def get_file_by_index(self, index: int) -> Optional[str]:
        if 0 <= index < len(self.last_search_results):
            return self.last_search_results[index]
        return None

    def get_last_search_file(self) -> Optional[str]:
        if self.last_search_results:
            return self.last_search_results[-1]
        return None

    # ---- Directory memory ----
    def set_last_directory(self, directory: Path) -> None:
        self.last_context_type = "directory"
        self.last_directory = directory

    def get_last_directory_file(self) -> Optional[str]:
        if not self.last_directory or not self.last_directory.exists():
            return None

        files = [
            f for f in self.last_directory.iterdir()
            if f.is_file()
            and not f.name.lower().endswith(".ini")
            and not f.name.startswith(".")
        ]

        if not files:
            return None

        files.sort(key=lambda f: f.stat().st_mtime, reverse=True)
        return str(files[0])

    # ---- Unified last file ----
    def get_last_file(self) -> Optional[str]:
        if self.last_context_type == "search":
            return self.get_last_search_file()

        if self.last_context_type == "directory":
            return self.get_last_directory_file()

        return None
