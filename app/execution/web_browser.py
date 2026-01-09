"""
Web browser controller (Chrome-based).
"""

import subprocess
import urllib.parse
from app.utils.logger import setup_logger


class WebBrowserController:
    def __init__(self) -> None:
        self.logger = setup_logger()

    def search_google(self, query: str) -> None:
        if not query:
            print("Search query missing.")
            return

        encoded_query = urllib.parse.quote_plus(query)
        url = f"https://www.google.com/search?q={encoded_query}"

        self.logger.info(f"Opening Chrome search: {query}")
        subprocess.run(
            ["start", "chrome", url],
            shell=True
        )
