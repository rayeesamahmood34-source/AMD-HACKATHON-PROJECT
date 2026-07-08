"""
Action Router
-------------

Routes a resolved action to the correct OS-specific executor (windows/linux/mac).

STATUS: placeholder — not yet implemented.
"""

# TODO: implement action router

class ActionRouter:
    def __init__(self, registry=None):
        self.registry = registry

    def dispatch(self, action_name, params=None):
        raise NotImplementedError

