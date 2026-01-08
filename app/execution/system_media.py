"""
System media control using Windows virtual key events.
Stable fallback implementation (no pycaw).
"""

import ctypes
from app.utils.logger import setup_logger


# Windows virtual key codes
VK_VOLUME_MUTE = 0xAD
VK_VOLUME_DOWN = 0xAE
VK_VOLUME_UP = 0xAF

KEYEVENTF_EXTENDEDKEY = 0x1
KEYEVENTF_KEYUP = 0x2


class SystemMediaController:
    def __init__(self) -> None:
        self.logger = setup_logger()
        self.logger.info("System media controller initialized (key-event mode).")

    def _press_key(self, vk_code: int) -> None:
        ctypes.windll.user32.keybd_event(
            vk_code, 0, KEYEVENTF_EXTENDEDKEY, 0
        )
        ctypes.windll.user32.keybd_event(
            vk_code, 0, KEYEVENTF_EXTENDEDKEY | KEYEVENTF_KEYUP, 0
        )

    def volume_up(self) -> None:
        self._press_key(VK_VOLUME_UP)
        print("Volume increased.")

    def volume_down(self) -> None:
        self._press_key(VK_VOLUME_DOWN)
        print("Volume decreased.")

    def mute(self) -> None:
        self._press_key(VK_VOLUME_MUTE)
        print("System muted.")

    def unmute(self) -> None:
        # Mute key toggles mute state
        self._press_key(VK_VOLUME_MUTE)
        print("System unmuted.")
