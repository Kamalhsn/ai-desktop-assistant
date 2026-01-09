"""
System display controller (brightness control).

Uses Windows PowerShell via subprocess.
Safe fallback implementation.
"""

import subprocess


class SystemDisplayController:
    def brightness_down(self) -> None:
        self._change_brightness(-10)

    def brightness_up(self) -> None:
        self._change_brightness(10)

    def _change_brightness(self, delta: int) -> None:
        """
        Adjust screen brightness by delta percentage.
        """
        try:
            command = (
                "(Get-WmiObject -Namespace root/WMI "
                "-Class WmiMonitorBrightnessMethods)"
                f".WmiSetBrightness(1, [Math]::Max(0, [Math]::Min(100, "
                f"(Get-WmiObject -Namespace root/WMI "
                "-Class WmiMonitorBrightness).CurrentBrightness + ({delta}))))"
            )

            subprocess.run(
                ["powershell", "-Command", command],
                capture_output=True,
                check=True,
            )

            if delta < 0:
                print("Brightness decreased.")
            else:
                print("Brightness increased.")

        except Exception as exc:
            print("Brightness control not supported.")
