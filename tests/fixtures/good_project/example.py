"""
Отличный модуль с хорошими практиками.
"""
def read_file(path: str) -> str:
    """Читает файл и возвращает содержимое."""
    try:
        with open(path, 'r') as f:
            return f.read()
    except FileNotFoundError:
        return ""