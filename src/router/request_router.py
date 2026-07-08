"""
Request Router
--------------

Routes incoming requests (API, voice, gesture) to the correct handler/subsystem.

STATUS: placeholder — not yet implemented.
"""

# TODO: implement request router

class RequestRouter:
    def __init__(self):
        self._routes = {}

    def register(self, name, handler):
        self._routes[name] = handler

    def route(self, name, payload):
        raise NotImplementedError

