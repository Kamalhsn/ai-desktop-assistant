"""
Agent planner with multi-step reasoning.
"""

from app.utils.logger import setup_logger


class AgentPlanner:
    def __init__(self) -> None:
        self.logger = setup_logger()

    def decide(self, user_input: str) -> dict | None:
        text = user_input.lower()

        plan = []

        # ---- Networking ----
        if "wifi off" in text or "turn off wifi" in text:
            plan.append({"tool": "network", "arguments": {"action": "wifi_off"}})

        if "wifi on" in text:
            plan.append({"tool": "network", "arguments": {"action": "wifi_on"}})

        # ---- Display ----
        if "lower brightness" in text:
            plan.append({"tool": "display", "arguments": {"action": "brightness_down"}})

        if "increase brightness" in text:
            plan.append({"tool": "display", "arguments": {"action": "brightness_up"}})

        # ---- Applications ----
        if "open chrome" in text:
            plan.append({"tool": "open_application", "arguments": {"app_name": "chrome"}})

        if "open settings" in text:
            plan.append({"tool": "network", "arguments": {"action": "settings"}})

        # ---- Browser search ----
        if "search" in text and "chrome" in text:
            query = text.split("search", 1)[1].strip()
            plan.append({"tool": "browser_search", "arguments": {"query": query}})

        if not plan:
            return None

        return {"plan": plan}
