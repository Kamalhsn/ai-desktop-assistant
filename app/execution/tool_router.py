"""
Tool execution router.

Validates and executes tool calls decided by the agent planner.
"""

from app.execution.app_launcher import ApplicationLauncher
from app.execution.file_explorer import FileExplorer
from app.execution.file_actions import FileActions
from app.utils.logger import setup_logger
from app.context.session_memory import SessionMemory


class ToolRouter:
    def __init__(self) -> None:
        self.logger = setup_logger()
        self.app_launcher = ApplicationLauncher()
        self.file_explorer = FileExplorer()
        self.file_actions = FileActions()
        self.memory = SessionMemory()

    def route(self, decision: dict) -> bool:
        if not decision:
            print("I didn’t understand that.")
            return True

        tool = decision.get("tool")
        args = decision.get("arguments", {})

        if not tool:
            print("No applicable action found.")
            return True

        self.logger.info(f"Routing tool: {tool} with args: {args}")

        # ---- Application tool ----
        if tool == "open_application":
            app_name = args.get("app_name")
            if not app_name:
                print("Missing application name.")
                return True

            if self.app_launcher.launch(app_name):
                self.memory.set_last_app(app_name)

            return True

        # ---- Directory tool ----
        if tool == "open_directory":
            directory = args.get("directory")
            if not directory:
                print("Missing directory name.")
                return True

            if self.file_explorer.open_directory(directory):
                self.memory.set_last_directory(directory)

            return True

        # ---- File search tool ----
        if tool == "search_files":
            query = args.get("query")
            extension = args.get("extension")

            results = self.file_explorer.search_files(query, extension)
            self.memory.set_search_results(results)

            if not results:
                print("No files found.")
            else:
                print("Found files:")
                for idx, path in enumerate(results[:5]):
                    print(f"{idx + 1}. {path}")

            return True

        # ---- Follow-up file open tool ----
        if tool == "open_file_by_index":
            index = args.get("index")
            if index is None:
                print("Missing file index.")
                return True

            file_path = self.memory.get_file_by_index(index)
            if not file_path:
                print("Invalid file selection.")
                return True

            self.file_actions.open_file(file_path)
            return True

        # ---- Unknown tool ----
        print(f"Unsupported tool: {tool}")
        return True
