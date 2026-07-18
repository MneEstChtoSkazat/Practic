import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import pytest
from analyzer.core import Analyzer
from pathlib import Path

FIXTURES_DIR = Path(__file__).parent / 'fixtures'

def test_good_project_no_issues():
    analyzer = Analyzer()
    results = analyzer.analyze_project(str(FIXTURES_DIR / 'good_project'))
    issues = [i for f in results for i in f['issues']]
    # В хорошем проекте не должно быть проблем
    assert len(issues) == 0
    analyzer.close()

def test_bad_project_finds_issues():
    analyzer = Analyzer()
    results = analyzer.analyze_project(str(FIXTURES_DIR / 'bad_project'))
    all_issues = [i for f in results for i in f['issues']]
    # Ожидаем найти eval, длинную функцию, отсутствие docstring, открытие без try, assert
    rule_names = {issue['rule'] for issue in all_issues}
    assert 'dangerous_eval' in rule_names
    assert 'function_length' in rule_names
    assert 'missing_docstring' in rule_names
    assert 'exception_handling' in rule_names
    assert 'assert_usage' in rule_names
    analyzer.close()