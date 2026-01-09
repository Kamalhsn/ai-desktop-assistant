"""
Tool execution router.

Executes actions decided by the agent planner.
"""

from app.execution.app_launcher import ApplicationLauncher
from app.execution.file_explorer import FileExplorer
from app.execution.file_actions import FileActions
from app.execution.system_media import SystemMediaController
from app.execution.system_display import SystemDisplayController
from app.execution.system_info import SystemInfoController
from app.utils.logger import setup_logger
from app.context.session_memory import SessionMemory


class ToolRouter:
    def __init__(self) -> None:
        self.logger = setup_logger()

        self.app_launcher = ApplicationLauncher()
        self.file_explorer = FileExplorer()
        self.file_actions = FileActions()
        self.media = SystemMediaController()
        self.display = SystemDisplayController()
        self.system_info = SystemInfoController()

        self.memory = SessionMemory()

    def route(self, decision: dict) -> bool:
        if not decision:
            print("I couldn’t understand that.")
            return True

        plan = decision.get("plan", [])

        if not plan:
            print("No action planned.")
            return True

        for step in plan:
            tool = step.get("tool")
            args = step.get("arguments", {})

            self.logger.info(f"Routing tool: {tool} with args: {args}")

            # ---------------- APPLICATION ----------------
            if tool == "open_application":
                app_name = args.get("app_name")
                if not app_name:
                    print("Missing application name.")
                    continue

                self.app_launcher.launch(app_name)
                self.memory.set_last_action(step)

            # ---------------- DISPLAY ----------------
            elif tool == "display":
                action = args.get("action")

                if action == "brightness_down":
                    self.display.brightness_down()
                elif action == "brightness_up":
                    self.display.brightness_up()
                else:
                    print("Unknown display action.")

                self.memory.set_last_action(step)

            # ---------------- MEDIA ----------------
            elif tool == "system_media_control":
                action = args.get("action")
                self.media.execute(action)
                self.memory.set_last_action(step)

            # ---------------- FILE EXPLORER ----------------
            elif tool == "open_directory":
                directory = args.get("directory")
                self.file_explorer.open_directory(directory)
                self.memory.set_last_action(step)

            elif tool == "search_files":
                query = args.get("query", "")
                extension = args.get("extension")
                results = self.file_explorer.search_files(query, extension)

                self.memory.set_search_results(results)
                self.memory.set_last_action(step)

                for i, path in enumerate(results[:5], 1):
                    print(f"{i}. {path}")

            elif tool == "open_file_by_index":
                index = args.get("index")
                file_path = self.memory.get_file_by_index(index)

                if file_path:
                    self.file_actions.open_file(file_path)
                    self.memory.set_last_action(step)
                else:
                    print("Invalid file selection.")

            elif tool == "open_previous_file":
                file_path = self.memory.get_previous_file()

                if file_path:
                    self.file_actions.open_file(file_path)
                    self.memory.set_last_action(step)
                else:
                    print("No previous file.")

            elif tool == "repeat_last_action":
                last = self.memory.get_last_action()
                if last:
                    self.route({"plan": [last]})
                else:
                    print("Nothing to repeat.")

            # ---------------- SYSTEM INFO ----------------
            elif tool == "system_info":
                info_type = args.get("type")
                self.system_info.show(info_type)

            else:
                print(f"Unsupported tool: {tool}")

        return True
