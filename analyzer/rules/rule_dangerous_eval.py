import ast
from .base_rule import BaseRule, Issue

class DangerousEvalRule(BaseRule):
    """Обнаруживает использование eval/exec (угроза инъекций)."""
    forbidden = {'eval', 'exec'}

    def check(self, file_path: str, tree: ast.AST, source: str) -> list:
        issues = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                if node.func.id in self.forbidden:
                    issues.append(Issue(
                        'dangerous_eval',
                        f'Вызов {node.func.id}() опасен. Избегайте использования.',
                        node.lineno,
                        severity='ERROR'
                    ))
        return issues