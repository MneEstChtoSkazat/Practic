import ast
from .base_rule import BaseRule, Issue

class FunctionLengthRule(BaseRule):
    """Функции не должны превышать max_lines строк (по умолчанию 50)."""
    def check(self, file_path: str, tree: ast.AST, source: str) -> list:
        max_lines = self.config.get('max_lines', 50)
        issues = []
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                # Вычисляем количество строк функции
                end_line = node.end_lineno if hasattr(node, 'end_lineno') else node.lineno
                length = end_line - node.lineno + 1
                if length > max_lines:
                    issues.append(Issue(
                        'function_length',
                        f'Функция "{node.name}" занимает {length} строк (макс. {max_lines}).',
                        node.lineno
                    ))
        return issues