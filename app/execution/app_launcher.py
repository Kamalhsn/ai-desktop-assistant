"""
Application launcher using configuration-driven registry.
"""

import subprocess
from app.utils.logger import setup_logger
from app.config.app_registry import APPLICATION_REGISTRY


class ApplicationLauncher:
    def __init__(self) -> None:
        self.logger = setup_logger()

    def launch(self, app_name: str) -> bool:
        app_name = app_name.lower().strip()

        app_config = APPLICATION_REGISTRY.get(app_name)
        if not app_config:
            self.logger.warning(f"Application not allowed: {app_name}")
            print(f"Application '{app_name}' is not supported.")
            return False

        command = app_config["command"]
        self.logger.info(f"Launching application: {app_name}")

        try:
            subprocess.Popen(command, shell=True)
            return True
        except Exception as exc:
            self.logger.error(f"Failed to launch {app_name}: {exc}")
            print(f"Failed to launch application: {app_name}")
            return False

    def close(self, app_name: str) -> None:
        # Still simulated — intentional
        self.logger.info(f"Close requested for application: {app_name}")
        print(f"Close operation simulated for '{app_name}'.")
