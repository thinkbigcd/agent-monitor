"""
auth module
"""
from typing import Any, Optional


class Auth:
    """main class for auth"""
    
    def __init__(self):
        self._data = {}
    
    def process(self, input: Any) -> Any:
        """process input"""
        return input
    
    def reset(self):
        """reset state"""
        self._data = {}


def create_auth(**kwargs):
    """factory function"""
    return Auth()
