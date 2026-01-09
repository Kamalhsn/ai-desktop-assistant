"""
Session memory.

Stores contextual state between commands.
"""


class SessionMemory:
    def __init__(self):
        self.last_action = None
        self.search_results = []
        self.current_file_index = None

    # -------- ACTION MEMORY --------

    def set_last_action(self, action: dict):
        """
        Save last action EXCEPT repeat actions.
        """
        if not action:
            return

        if action.get("tool") in ("repeat_last_action",):
            return

        self.last_action = action

    def get_last_action(self):
        return self.last_action

    # -------- SEARCH MEMORY --------

    def set_search_results(self, results):
        self.search_results = results or []
        self.current_file_index = None

    def get_search_results(self):
        return self.search_results

    # -------- FILE NAVIGATION --------

    def set_current_file_index(self, index: int):
        self.current_file_index = index

    def get_current_file_index(self):
        return self.current_file_index

    def get_file_by_index(self, index: int):
        if not self.search_results:
            return None

        try:
            return self.search_results[index]
        except IndexError:
            return None
