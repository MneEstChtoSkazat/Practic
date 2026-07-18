import yaml
from pathlib import Path
from typing import List, Dict

def load_config(path: str) -> Dict:
    with open(path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def find_python_files(project_dir: str) -> List[str]:
    py_files = []
    for path in Path(project_dir).rglob('*.py'):
        py_files.append(str(path))
    return py_files