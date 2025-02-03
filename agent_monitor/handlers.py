"""
handlers module
"""
from typing import Any, Optional


class Handlers:
    """main class for handlers"""
    
    def __init__(self):
        self._data = {}
    
    def process(self, input: Any) -> Any:
        """process input"""
        return input
    
    def reset(self):
        """reset state"""
        self._data = {}


def create_handlers(**kwargs):
    """factory function"""
    return Handlers()
