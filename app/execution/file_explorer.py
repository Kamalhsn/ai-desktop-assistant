"""
File Explorer tool.

Handles safe directory opening and file searching.
"""

from pathlib import Path
import os


class FileExplorer:
    DIRECTORY_MAP = {
        "documents": Path.home() / "Documents",
        "downloads": Path.home() / "Downloads",
        "desktop": Path.home() / "Desktop",
    }

    def open_directory(self, name: str) -> Path | None:
        path = self.DIRECTORY_MAP.get(name.lower())
        if not path or not path.exists():
            print(f"Directory '{name}' is not supported.")
            return None

        os.startfile(path)
        print(f"{name} opened.")
        return path

    def search_files(self, query: str, extension: str | None = None) -> list[Path]:
        results = []
        home = Path.home()

        for root, _, files in os.walk(home):
            for file in files:
                if query.lower() in file.lower():
                    if extension and not file.lower().endswith(extension.lower()):
                        continue
                    results.append(Path(root) / file)

            if len(results) >= 20:
                break

        return results
