import ast
from .base_rule import BaseRule, Issue

class AssertUsageRule(BaseRule):
    """Предупреждает, что assert не должен использоваться в production-коде."""
    def check(self, file_path: str, tree: ast.AST, source: str) -> list:
        issues = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Assert):
                issues.append(Issue(
                    'assert_usage',
                    'Использование assert допустимо только для тестов.',
                    node.lineno,
                    severity='WARNING'
                ))
        return issues