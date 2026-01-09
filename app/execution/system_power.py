"""
System power and control panel operations (Windows).
"""

import os
import subprocess
from app.utils.logger import setup_logger


class SystemPowerController:
    def __init__(self) -> None:
        self.logger = setup_logger()

    def shutdown(self) -> None:
        self.logger.info("System shutdown requested.")
        os.system("shutdown /s /t 5")

    def restart(self) -> None:
        self.logger.info("System restart requested.")
        os.system("shutdown /r /t 5")

    def sleep(self) -> None:
        self.logger.info("System sleep requested.")
        subprocess.run(
            ["rundll32.exe", "powrprof.dll,SetSuspendState", "0,1,0"],
            shell=True
        )

    def open_control_panel(self) -> None:
        self.logger.info("Opening Control Panel.")
        subprocess.run(["control"], shell=True)

    def open_settings(self) -> None:
        self.logger.info("Opening Windows Settings.")
        subprocess.run(["start", "ms-settings:"], shell=True)
