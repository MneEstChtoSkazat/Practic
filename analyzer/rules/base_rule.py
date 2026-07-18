import ast
from abc import ABC, abstractmethod
from typing import List, Dict, Any

class Issue:
    def __init__(self, rule_name: str, message: str, line: int, severity: str = 'WARNING'):
        self.rule_name = rule_name
        self.message = message
        self.line = line
        self.severity = severity

    def to_dict(self) -> Dict[str, Any]:
        return {
            'rule': self.rule_name,
            'message': self.message,
            'line': self.line,
            'severity': self.severity
        }

class BaseRule(ABC):
    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.enabled = self.config.get('enabled', True)

    @abstractmethod
    def check(self, file_path: str, tree: ast.AST, source: str) -> List[Issue]:
        ...