"""
System and memory information controller.
Provides accurate and differentiated system metrics.
"""

import psutil
import platform
from app.utils.logger import setup_logger


class SystemInfoController:
    def __init__(self) -> None:
        self.logger = setup_logger()

    # -------- Battery --------
    def battery_status(self) -> None:
        battery = psutil.sensors_battery()
        if not battery:
            print("Battery information not available.")
            return

        status = "Charging" if battery.power_plugged else "Not charging"
        print(f"Battery: {battery.percent}% | {status}")

    # -------- CPU --------
    def cpu_usage(self) -> None:
        usage = psutil.cpu_percent(interval=1)
        print(f"CPU Usage: {usage}%")

    # -------- Memory (Detailed) --------
    def memory_usage(self) -> None:
        mem = psutil.virtual_memory()

        used = mem.used // (1024 ** 2)
        available = mem.available // (1024 ** 2)
        cached = getattr(mem, "cached", 0) // (1024 ** 2)
        total = mem.total // (1024 ** 2)

        print("Memory Usage:")
        print(f"  Used       : {used} MB")
        print(f"  Available  : {available} MB")
        print(f"  Cached     : {cached} MB")
        print(f"  Total      : {total} MB")
        print(f"  Usage      : {mem.percent}%")

    # -------- RAM (Active only) --------
    def ram_usage(self) -> None:
        mem = psutil.virtual_memory()
        used = mem.used // (1024 ** 2)
        total = mem.total // (1024 ** 2)

        print(f"RAM Usage: {used} MB / {total} MB ({mem.percent}%)")

    # -------- System --------
    def system_info(self) -> None:
        print("System Information:")
        print(f"OS        : {platform.system()} {platform.release()}")
        print(f"Machine  : {platform.machine()}")
        print(f"Processor: {platform.processor()}")
