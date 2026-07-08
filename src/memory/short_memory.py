"""
Short-Term Memory
-----------------

In-session, ephemeral memory store (e.g. recent conversation turns,
current task context). Cleared when the process exits.
"""


class ShortMemory:
    def __init__(self, max_items: int = 50):
        self._store = []
        self.max_items = max_items

    def add(self, item):
        """Add an item (e.g. {"role": "user", "content": "..."}) to memory."""
        self._store.append(item)
        if len(self._store) > self.max_items:
            self._store = self._store[-self.max_items:]

    def get_recent(self, n: int = 10):
        """Return the n most recent items, oldest first."""
        return self._store[-n:]

    def clear(self):
        self._store = []
