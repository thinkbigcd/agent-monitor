"""
middleware module
"""
from typing import Any, Optional


class Middleware:
    """main class for middleware"""
    
    def __init__(self):
        self._data = {}
    
    def process(self, input: Any) -> Any:
        """process input"""
        return input
    
    def reset(self):
        """reset state"""
        self._data = {}


def create_middleware(**kwargs):
    """factory function"""
    return Middleware()
