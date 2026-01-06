"""
Command execution layer with session context and defensive validation.
"""

from app.nlp.intent_schema import Intent
from app.utils.logger import setup_logger
from app.execution.app_launcher import ApplicationLauncher
from app.context.session_state import SessionState
from app.config.constants import (
    INTENT_EXIT,
    INTENT_OPEN_APP,
    INTENT_OPEN_LAST,
    INTENT_CLOSE_LAST,
    INTENT_UNKNOWN,
    MSG_UNSUPPORTED,
    MSG_NO_PREVIOUS_APP,
)


class CommandExecutor:
    def __init__(self) -> None:
        self.logger = setup_logger()
        self.app_launcher = ApplicationLauncher()
        self.session = SessionState()

    def execute(self, intent: Intent) -> bool:
        # ---------- Defensive validation ----------
        if not isinstance(intent, Intent):
            self.logger.error("Non-Intent object received by executor.")
            print(MSG_UNSUPPORTED)
            return True

        if not isinstance(intent.name, str):
            self.logger.error("Intent name is invalid.")
            print(MSG_UNSUPPORTED)
            return True

        if intent.parameters is None:
            intent.parameters = {}

        self.logger.info(f"Executing intent: {intent.name}")

        # ---------- Intent handling ----------
        if intent.name == INTENT_EXIT:
            return False

        if intent.name == INTENT_OPEN_APP:
            app_name = intent.parameters.get("app_name")

            if not app_name or not isinstance(app_name, str):
                self.logger.warning("OPEN_APPLICATION intent missing valid app_name.")
                print(MSG_UNSUPPORTED)
                return True

            if self.app_launcher.launch(app_name):
                self.session.set_last_app(app_name)

            return True

        if intent.name == INTENT_OPEN_LAST:
            last_app = self.session.get_last_app()
            if not last_app:
                print(MSG_NO_PREVIOUS_APP)
                return True

            self.app_launcher.launch(last_app)
            return True

        if intent.name == INTENT_CLOSE_LAST:
            last_app = self.session.get_last_app()
            if not last_app:
                print(MSG_NO_PREVIOUS_APP)
                return True

            self.app_launcher.close(last_app)
            return True

        if intent.name == INTENT_UNKNOWN:
            print(MSG_UNSUPPORTED)
            return True

        # ---------- Final fallback ----------
        self.logger.warning(f"Unhandled intent type encountered: {intent.name}")
        print(MSG_UNSUPPORTED)
        return True
