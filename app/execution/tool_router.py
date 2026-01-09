"""
Central tool router.

Routes agent-decided tools to concrete system controllers.
"""

from app.execution.system_info import SystemInfoController
from app.execution.network_controller import NetworkController
from app.execution.display_controller import DisplayController
from app.utils.logger import setup_logger


class ToolRouter:
    def __init__(self) -> None:
        self.logger = setup_logger()
        self.system_info = SystemInfoController()
        self.network = NetworkController()
        self.display = DisplayController()

    def route(self, step: dict) -> bool:
        tool = step.get("tool")
        args = step.get("arguments", {})

        self.logger.info(f"Routing tool: {tool} with args: {args}")

        # ---------- System Info ----------
        if tool == "system_info":
            info_type = args.get("type")

            if info_type == "battery":
                self.system_info.battery_status()
            elif info_type == "cpu":
                self.system_info.cpu_usage()
            elif info_type == "ram":
                self.system_info.ram_usage()
            elif info_type == "memory":
                self.system_info.memory_usage()
            elif info_type == "system":
                self.system_info.system_info()
            else:
                print("Unsupported system info request.")

            return True

        # ---------- Network ----------
        if tool == "network":
            action = args.get("action")

            if action == "status":
                self.network.wifi_status()
            elif action == "on":
                self.network.wifi_on()
            elif action == "off":
                self.network.wifi_off()
            elif action == "bluetooth":
                self.network.open_bluetooth_settings()
            elif action == "settings":
                self.network.open_network_settings()
            else:
                print("Unsupported network action.")

            return True

        # ---------- Display ----------
        if tool == "display":
            action = args.get("action")

            if action == "up":
                self.display.brightness_up()
            elif action == "down":
                self.display.brightness_down()
            else:
                print("Unsupported display action.")

            return True

        # ---------- Exit ----------
        if tool == "exit":
            print("Exiting application.")
            return False

        print(f"Unsupported tool: {tool}")
        return True
