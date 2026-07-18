import ast
from .base_rule import BaseRule, Issue

class ExceptionHandlingRule(BaseRule):
    """Проверяет, что операции с файлами и сетью обёрнуты в try-except."""
    dangerous_calls = ['open', 'requests.get', 'requests.post', 'urlopen']

    def check(self, file_path: str, tree: ast.AST, source: str) -> list:
        issues = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                if node.func.id in self.dangerous_calls:
                    if not self._in_try_block(tree, node):
                        issues.append(Issue(
                            'exception_handling',
                            f'Вызов "{node.func.id}" должен быть внутри try-except.',
                            node.lineno
                        ))
        return issues

    def _in_try_block(self, tree: ast.AST, target_node: ast.AST) -> bool:
        """Проверяет, находится ли узел внутри try-блока."""
        for node in ast.walk(tree):
            if isinstance(node, ast.Try):
                for child in ast.walk(node):
                    if child is target_node:
                        return True
        return False