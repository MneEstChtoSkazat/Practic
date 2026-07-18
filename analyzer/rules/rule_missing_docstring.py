import ast
from .base_rule import BaseRule, Issue

class MissingDocstringRule(BaseRule):
    """Проверяет наличие docstring у функций и классов (кроме приватных)."""
    def check(self, file_path: str, tree: ast.AST, source: str) -> list:
        issues = []
        for node in ast.walk(tree):
            # Проверяем только функции и классы — у Module нет lineno
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                name = node.name
                if name.startswith('_') and name != '__init__':
                    continue
                if not ast.get_docstring(node):
                    issues.append(Issue(
                        rule_name='missing_docstring',
                        message=f'{type(node).__name__} "{name}" не имеет docstring.',
                        line=node.lineno
                    ))
        return issues