"""
Tool execution router.

Routes agent-decided tool actions to concrete system operations.
"""

from app.execution.app_launcher import ApplicationLauncher
from app.execution.file_explorer import FileExplorer
from app.execution.file_actions import FileActions
from app.execution.system_media import SystemMediaController
from app.context.session_memory import SessionMemory
from app.utils.logger import setup_logger


class ToolRouter:
    def __init__(self) -> None:
        self.logger = setup_logger()

        self.app_launcher = ApplicationLauncher()
        self.file_explorer = FileExplorer()
        self.file_actions = FileActions()

        # Media controller may fail on some systems — handled safely
        try:
            self.media = SystemMediaController()
        except Exception as exc:
            self.logger.error(f"Media controller unavailable: {exc}")
            self.media = None

        self.memory = SessionMemory()

    def route(self, step: dict) -> bool:
        if not step:
            print("I couldn't understand that instruction.")
            return True

        tool = step.get("tool")
        args = step.get("arguments", {})

        self.logger.info(f"Routing tool: {tool} with args: {args}")

        # ---------------- APPLICATION ----------------
        if tool == "open_application":
            app_name = args.get("app_name")
            if not app_name:
                print("Missing application name.")
                return True

            if self.app_launcher.launch(app_name):
                self.memory.set_last_app(app_name)

            return True

        # ---------------- DIRECTORY ----------------
        if tool == "open_directory":
            directory = args.get("directory")
            if not directory:
                print("Missing directory name.")
                return True

            if self.file_explorer.open_directory(directory):
                self.memory.set_last_directory(directory)

            return True

        # ---------------- FILE SEARCH ----------------
        if tool == "search_files":
            query = args.get("query", "")
            extension = args.get("extension")

            results = self.file_explorer.search_files(query, extension)
            self.memory.set_search_results(results)

            if not results:
                print("No files found.")
                return True

            print("Found files:")
            for idx, path in enumerate(results[:10]):
                print(f"{idx + 1}. {path}")

            return True

        # ---------------- OPEN FILE BY INDEX ----------------
        if tool == "open_file_by_index":
            index = args.get("index")
            if index is None:
                print("Missing file index.")
                return True

            results = self.memory.get_search_results()
            if not results:
                print("No search results available.")
                return True

            try:
                file_path = results[index]
            except IndexError:
                print("Invalid file selection.")
                return True

            self.logger.info(f"Opening file: {file_path}")
            self.file_actions.open_file(file_path)
            self.memory.set_last_opened_index(index)

            return True

        # ---------------- OPEN PREVIOUS FILE ----------------
        if tool == "open_previous_file":
            results = self.memory.get_search_results()
            if not results:
                print("No previous search results available.")
                return True

            current_index = self.memory.get_last_opened_index()
            if current_index is None:
                print("No file has been opened yet.")
                return True

            if current_index <= 0:
                print("You are already at the first file.")
                return True

            new_index = current_index - 1
            file_path = results[new_index]

            self.logger.info(f"Opening previous file: {file_path}")
            self.file_actions.open_file(file_path)
            self.memory.set_last_opened_index(new_index)

            return True

        # ---------------- OPEN LAST FILE ----------------
        if tool == "open_last_file":
            results = self.memory.get_search_results()
            if not results:
                print("No search results available.")
                return True

            last_index = len(results) - 1
            file_path = results[last_index]

            self.logger.info(f"Opening last file: {file_path}")
            self.file_actions.open_file(file_path)
            self.memory.set_last_opened_index(last_index)

            return True

        # ---------------- SYSTEM MEDIA ----------------
        if tool == "system_media_control":
            if not self.media:
                print("Media control unavailable.")
                return True

            action = args.get("action")
            if not action:
                print("Missing media action.")
                return True

            self.media.execute(action)
            return True

        # ---------------- FALLBACK ----------------
        print(f"Unsupported tool: {tool}")
        return True
