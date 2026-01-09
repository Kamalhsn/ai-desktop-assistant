"""
Browser automation controller.
"""

import webbrowser


class BrowserController:
    def search(self, query: str) -> None:
        if not query:
            return

        url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
        webbrowser.open(url)
        print(f"Searching in browser: {query}")
