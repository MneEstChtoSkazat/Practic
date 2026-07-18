import ast
from .base_rule import BaseRule, Issue

class CyclomaticComplexityRule(BaseRule):
    """Проверка цикломатической сложности МакКейба (макс. 10)."""
    def check(self, file_path: str, tree: ast.AST, source: str) -> list:
        max_complexity = self.config.get('max_complexity', 10)
        issues = []
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                complexity = self._calculate_complexity(node)
                if complexity > max_complexity:
                    issues.append(Issue(
                        'cyclomatic_complexity',
                        f'Цикломатическая сложность функции "{node.name}" = {complexity} (порог {max_complexity}).',
                        node.lineno
                    ))
        return issues

    def _calculate_complexity(self, func_node: ast.FunctionDef) -> int:
        complexity = 1
        for n in ast.walk(func_node):
            if isinstance(n, (ast.If, ast.For, ast.While, ast.And, ast.Or, ast.ExceptHandler,
                              ast.With, ast.Assert, ast.comprehension)):
                complexity += 1
            elif isinstance(n, ast.BoolOp):
                complexity += len(n.values) - 1
        return complexity