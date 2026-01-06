"""
Application launcher with controlled registry.
"""

import subprocess
from typing import Dict
from app.utils.logger import setup_logger


class ApplicationLauncher:
    def __init__(self) -> None:
        self.logger = setup_logger()
        self._registry: Dict[str, str] = {
            "notepad": "notepad.exe",
            "calculator": "calc.exe",
        }

    def launch(self, app_name: str) -> bool:
        executable = self._registry.get(app_name)

        if not executable:
            self.logger.warning(f"Application not allowed: {app_name}")
            print(f"Application '{app_name}' is not supported.")
            return False

        try:
            self.logger.info(f"Launching application: {app_name}")
            subprocess.Popen([executable])
            print(f"{app_name} opened.")
            return True
        except Exception as exc:
            self.logger.exception(f"Failed to open {app_name}: {exc}")
            print(f"Failed to open {app_name}.")
            return False

    def close(self, app_name: str) -> None:
        self.logger.info(f"Close requested for application: {app_name}")
        print(f"Close operation simulated for '{app_name}'.")
