"""
Agent planner for system, network, display, and basic OS actions.
"""

from app.utils.logger import setup_logger


class AgentPlanner:
    def __init__(self) -> None:
        self.logger = setup_logger()

    def decide(self, user_input: str) -> dict | None:
        text = user_input.lower().strip()

        # ---------- Battery ----------
        if "battery" in text:
            return {
                "plan": [
                    {"tool": "system_info", "arguments": {"type": "battery"}}
                ]
            }

        # ---------- CPU ----------
        if "cpu" in text:
            return {
                "plan": [
                    {"tool": "system_info", "arguments": {"type": "cpu"}}
                ]
            }

        # ---------- RAM ----------
        if "ram" in text:
            return {
                "plan": [
                    {"tool": "system_info", "arguments": {"type": "ram"}}
                ]
            }

        # ---------- Memory ----------
        if "memory" in text or "available memory" in text:
            return {
                "plan": [
                    {"tool": "system_info", "arguments": {"type": "memory"}}
                ]
            }

        # ---------- Wi-Fi ----------
        if "wifi status" in text or "wi-fi status" in text:
            return {
                "plan": [
                    {"tool": "network", "arguments": {"action": "status"}}
                ]
            }

        if "wifi on" in text or "turn on wifi" in text:
            return {
                "plan": [
                    {"tool": "network", "arguments": {"action": "on"}}
                ]
            }

        if "wifi off" in text or "turn off wifi" in text:
            return {
                "plan": [
                    {"tool": "network", "arguments": {"action": "off"}}
                ]
            }

        # ---------- Bluetooth ----------
        if "bluetooth" in text:
            return {
                "plan": [
                    {"tool": "network", "arguments": {"action": "bluetooth"}}
                ]
            }

        # ---------- Brightness ----------
        if "brightness up" in text or "increase brightness" in text:
            return {
                "plan": [
                    {"tool": "display", "arguments": {"action": "up"}}
                ]
            }

        if "brightness down" in text or "decrease brightness" in text:
            return {
                "plan": [
                    {"tool": "display", "arguments": {"action": "down"}}
                ]
            }

        # ---------- Network settings ----------
        if "network settings" in text:
            return {
                "plan": [
                    {"tool": "network", "arguments": {"action": "settings"}}
                ]
            }

        # ---------- Exit ----------
        if text in ("exit", "quit", "close"):
            return {
                "plan": [
                    {"tool": "exit", "arguments": {}}
                ]
            }

        return None
