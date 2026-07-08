"""
Action Registry
---------------

Central registry mapping action names to their implementations/metadata.

STATUS: placeholder — not yet implemented.
"""

# TODO: implement action registry

class ActionRegistry:
    def __init__(self):
        self._actions = {}

    def register(self, name, func):
        self._actions[name] = func

    def get(self, name):
        return self._actions.get(name)

