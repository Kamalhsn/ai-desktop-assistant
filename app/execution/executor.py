"""
Command execution layer with session context.
"""

from app.nlp.intent_schema import Intent
from app.utils.logger import setup_logger
from app.execution.app_launcher import ApplicationLauncher
from app.context.session_state import SessionState


class CommandExecutor:
    def __init__(self) -> None:
        self.logger = setup_logger()
        self.app_launcher = ApplicationLauncher()
        self.session = SessionState()

    def execute(self, intent: Intent) -> bool:
        self.logger.info(f"Executing intent: {intent.name}")

        if intent.name == "EXIT":
            return False

        if intent.name == "OPEN_APPLICATION":
            app_name = intent.parameters.get("app_name")
            if self.app_launcher.launch(app_name):
                self.session.set_last_app(app_name)
            return True

        if intent.name == "OPEN_LAST_APPLICATION":
            last_app = self.session.get_last_app()
            if not last_app:
                print("No previous application to open.")
                return True
            self.app_launcher.launch(last_app)
            return True

        if intent.name == "CLOSE_LAST_APPLICATION":
            last_app = self.session.get_last_app()
            if not last_app:
                print("No application to close.")
                return True
            self.app_launcher.close(last_app)
            return True

        if intent.name == "UNKNOWN":
            print("Unsupported command.")
            return True

        print("Unhandled command.")
        return True
