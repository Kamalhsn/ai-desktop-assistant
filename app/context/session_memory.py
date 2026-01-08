"""
Session-level memory.

Stores contextual state across agent actions:
- last opened application
- last opened directory
- last search results
- last opened file index
"""

from typing import List, Optional


class SessionMemory:
    def __init__(self) -> None:
        self.last_app: Optional[str] = None
        self.last_directory: Optional[str] = None

        self.search_results: List[str] = []
        self.last_opened_index: Optional[int] = None

    # ---------------- APPLICATION ----------------
    def set_last_app(self, app_name: str) -> None:
        self.last_app = app_name

    def get_last_app(self) -> Optional[str]:
        return self.last_app

    # ---------------- DIRECTORY ----------------
    def set_last_directory(self, directory: str) -> None:
        self.last_directory = directory

    def get_last_directory(self) -> Optional[str]:
        return self.last_directory

    # ---------------- FILE SEARCH ----------------
    def set_search_results(self, results: List[str]) -> None:
        self.search_results = results
        self.last_opened_index = None  # reset pointer on new search

    def get_search_results(self) -> List[str]:
        return self.search_results

    # ---------------- FILE NAVIGATION ----------------
    def set_last_opened_index(self, index: int) -> None:
        self.last_opened_index = index

    def get_last_opened_index(self) -> Optional[int]:
        return self.last_opened_index
