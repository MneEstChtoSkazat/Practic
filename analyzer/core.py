import ast
import os
import sys
import yaml
from pathlib import Path
from typing import List, Dict, Any
from .rules import get_all_rules
from .database import Database
from .utils import load_config, find_python_files

class Analyzer:
    def __init__(self, config_path: str = None):
        if config_path is None:
            config_path = Path(__file__).parent / 'config.yaml'
        self.config = load_config(config_path)
        self.rules = get_all_rules(self.config)
        self.db = Database(self.config.get('database', 'sqlite:///analysis.db'))
        self.results = []

    def analyze_project(self, project_path: str):
        """Основной метод анализа всех Python-файлов в директории."""
        py_files = find_python_files(project_path)
        for file_path in py_files:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    source = f.read()
                tree = ast.parse(source, filename=file_path)
                file_issues = []
                for rule in self.rules:
                    issues = rule.check(file_path, tree, source)
                    file_issues.extend(issues)
                # Сохраняем в БД
                if file_issues:
                    self.db.save_analysis(file_path, file_issues)
                self.results.append({
                    'file': file_path,
                    'issues': [issue.to_dict() for issue in file_issues]
                })
            except SyntaxError as e:
                self.results.append({
                    'file': file_path,
                    'issues': [{'rule': 'SyntaxError', 'message': str(e), 'line': 0, 'severity': 'ERROR'}]
                })
            except Exception as e:
                self.results.append({
                    'file': file_path,
                    'issues': [{'rule': 'ParserError', 'message': str(e), 'line': 0, 'severity': 'ERROR'}]
                })
        return self.results

    def get_report(self, format='dict') -> Any:
        """Возвращает результаты анализа."""
        return self.results

    def close(self):
        self.db.close()