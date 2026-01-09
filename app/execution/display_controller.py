"""
Display controller (brightness control).
"""

import subprocess
from app.utils.logger import setup_logger


class DisplayController:
    def __init__(self) -> None:
        self.logger = setup_logger()

    def brightness_up(self) -> None:
        subprocess.run(
            'powershell "(Get-WmiObject -Namespace root/WMI '
            '-Class WmiMonitorBrightnessMethods).WmiSetBrightness(1,90)"',
            shell=True,
        )
        print("Brightness increased.")

    def brightness_down(self) -> None:
        subprocess.run(
            'powershell "(Get-WmiObject -Namespace root/WMI '
            '-Class WmiMonitorBrightnessMethods).WmiSetBrightness(1,30)"',
            shell=True,
        )
        print("Brightness decreased.")
