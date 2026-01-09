"""
Network and connectivity controller (Windows).
"""

import subprocess
from app.utils.logger import setup_logger


class NetworkController:
    def __init__(self) -> None:
        self.logger = setup_logger()

    def wifi_status(self) -> None:
        result = subprocess.run(
            ["netsh", "interface", "show", "interface"],
            capture_output=True,
            text=True,
        )
        print(result.stdout)

    def wifi_on(self) -> None:
        subprocess.run(
            ["netsh", "interface", "set", "interface", "Wi-Fi", "enabled"],
            shell=True,
        )
        print("Wi-Fi turned ON.")

    def wifi_off(self) -> None:
        subprocess.run(
            ["netsh", "interface", "set", "interface", "Wi-Fi", "disabled"],
            shell=True,
        )
        print("Wi-Fi turned OFF.")

    def open_network_settings(self) -> None:
        subprocess.run("start ms-settings:network", shell=True)
        print("Network settings opened.")

    def open_bluetooth_settings(self) -> None:
        subprocess.run("start ms-settings:bluetooth", shell=True)
        print("Bluetooth settings opened.")
