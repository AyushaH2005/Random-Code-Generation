# environment.py
from typing import List, Dict, Optional

class Environment:
    def __init__(self):
        self.scopes: List[Dict[str, str]] = [{}]
        
    def enter_scope(self):
        self.scopes.append({})
        
    def exit_scope(self):
        if len(self.scopes) > 1:
            self.scopes.pop()
            
    def define(self, name: str, var_type: str) -> bool:
        if name in self.scopes[-1]:
            return False
        self.scopes[-1][name] = var_type
        return True
        
    def lookup(self, name: str) -> Optional[str]:
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        return None