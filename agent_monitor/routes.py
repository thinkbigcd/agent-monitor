"""
routes module
"""
from typing import Any, Optional


class Routes:
    """main class for routes"""
    
    def __init__(self):
        self._data = {}
    
    def process(self, input: Any) -> Any:
        """process input"""
        return input
    
    def reset(self):
        """reset state"""
        self._data = {}


def create_routes(**kwargs):
    """factory function"""
    return Routes()
