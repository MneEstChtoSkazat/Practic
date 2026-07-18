import ast
from .base_rule import BaseRule, Issue

class UnusedImportsRule(BaseRule):
    """Обнаруживает импорты, которые нигде не используются."""
    def check(self, file_path: str, tree: ast.AST, source: str) -> list:
        issues = []
        imports = {}
        used_names = set()

        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    name = alias.asname if alias.asname else alias.name
                    imports[name] = node.lineno
            elif isinstance(node, ast.ImportFrom):
                for alias in node.names:
                    name = alias.asname if alias.asname else alias.name
                    imports[name] = node.lineno
            elif isinstance(node, ast.Name):
                used_names.add(node.id)
            # Также учитываем обращения через атрибуты (например, os.path)
            # Но для простоты пропустим

        for name, lineno in imports.items():
            if name not in used_names:
                issues.append(Issue(
                    'unused_import',
                    f'Импорт "{name}" не используется.',
                    lineno
                ))
        return issues