"""
Application launcher tool.

Responsible for safely launching and closing
whitelisted desktop applications.
"""

import subprocess
from app.config.app_registry import APPLICATION_REGISTRY
from app.utils.logger import setup_logger


class ApplicationLauncher:
    def __init__(self) -> None:
        self.logger = setup_logger()

    def launch(self, app_name: str) -> bool:
        app_key = app_name.lower().strip()

        if app_key not in APPLICATION_REGISTRY:
            self.logger.warning(f"Application not allowed: {app_name}")
            print(f"Application '{app_name}' is not supported.")
            return False

        command = APPLICATION_REGISTRY[app_key]["command"]

        try:
            self.logger.info(f"Launching application: {app_key}")
            subprocess.Popen(command, shell=True)
            print(f"{app_key} opened.")
            return True

        except Exception as exc:
            self.logger.exception(f"Failed to launch {app_key}: {exc}")
            print(f"Failed to open {app_key}.")
            return False

    def close(self, app_name: str) -> None:
        # NOTE: real process tracking comes later
        self.logger.info(f"Close requested for application: {app_name}")
        print(f"Close operation simulated for '{app_name}'.")
