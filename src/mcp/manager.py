"""
MCP Manager
-----------

Manages lifecycle (start/stop/health-check) of configured MCP servers.

STATUS: placeholder — not yet implemented.
"""

# TODO: implement mcp manager

class MCPManager:
    def __init__(self):
        self._servers = {}

    def start_all(self):
        raise NotImplementedError

    def stop_all(self):
        raise NotImplementedError

