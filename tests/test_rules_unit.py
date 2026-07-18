"""
Модуль с unit-тестами для каждого правила статического анализа.
Каждый тест создаёт синтетический AST-фрагмент и проверяет,
находит ли правило ожидаемые нарушения.
"""
import ast
import pytest

from analyzer.rules.base_rule import Issue
from analyzer.rules.rule_missing_docstring import MissingDocstringRule
from analyzer.rules.rule_function_length import FunctionLengthRule
from analyzer.rules.rule_cyclomatic_complexity import CyclomaticComplexityRule
from analyzer.rules.rule_unused_imports import UnusedImportsRule
from analyzer.rules.rule_exception_handling import ExceptionHandlingRule
from analyzer.rules.rule_assert_usage import AssertUsageRule
from analyzer.rules.rule_dangerous_eval import DangerousEvalRule


# ================== MissingDocstringRule ==================
def test_missing_docstring_triggered_on_function():
    source = "def foo(): pass"
    tree = ast.parse(source)
    rule = MissingDocstringRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 1
    assert issues[0].rule_name == "missing_docstring"
    assert issues[0].line == 1


def test_missing_docstring_triggered_on_class():
    source = "class MyClass: pass"
    tree = ast.parse(source)
    rule = MissingDocstringRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 1
    assert issues[0].rule_name == "missing_docstring"


def test_missing_docstring_skips_private_function():
    source = "def _private(): pass"
    tree = ast.parse(source)
    rule = MissingDocstringRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 0


def test_missing_docstring_skips_function_with_docstring():
    source = 'def foo():\n    """Doc."""\n    pass'
    tree = ast.parse(source)
    rule = MissingDocstringRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 0


# ================== FunctionLengthRule ==================
def test_function_length_exceeds_limit():
    # Функция, занимающая более 10 строк (лимит для теста 10)
    source = (
        "def long_func():\n"
        + "\n".join(["    a = 1"] * 12)
    )
    tree = ast.parse(source)
    rule = FunctionLengthRule({"max_lines": 10})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 1
    assert issues[0].rule_name == "function_length"


def test_function_length_within_limit():
    source = "def short_func():\n    return 1"
    tree = ast.parse(source)
    rule = FunctionLengthRule({"max_lines": 10})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 0


def test_function_length_default_limit():
    # По умолчанию max_lines = 50; создадим функцию из 60 строк
    source = "def long_func():\n" + "\n".join(["    a = 1"] * 60)
    tree = ast.parse(source)
    rule = FunctionLengthRule({})  # default 50
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 1


# ================== CyclomaticComplexityRule ==================
def test_cyclomatic_complexity_high():
    source = """
def complex_func(x):
    if x > 0:
        for i in range(x):
            while True:
                if i % 2:
                    break
                elif i % 3:
                    pass
    return x
"""
    tree = ast.parse(source)
    rule = CyclomaticComplexityRule({"max_complexity": 5})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 1
    assert issues[0].rule_name == "cyclomatic_complexity"


def test_cyclomatic_complexity_low():
    source = "def simple_func():\n    return 42"
    tree = ast.parse(source)
    rule = CyclomaticComplexityRule({"max_complexity": 5})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 0


def test_cyclomatic_complexity_default_threshold():
    # Сложность 1 (простая функция) – не должна превышать 10
    source = "def simple(): pass"
    tree = ast.parse(source)
    rule = CyclomaticComplexityRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 0


# ================== UnusedImportsRule ==================
def test_unused_import_detected():
    source = "import os\ndef foo(): pass"
    tree = ast.parse(source)
    rule = UnusedImportsRule({})
    issues = rule.check("dummy.py", tree, source)
    assert any(iss.rule_name == "unused_import" and "os" in iss.message for iss in issues)


def test_unused_import_not_triggered_when_used():
    source = "import os\ndef foo():\n    os.path.join('a', 'b')"
    tree = ast.parse(source)
    rule = UnusedImportsRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 0


def test_unused_import_multiple():
    source = "import sys, os\ndef foo():\n    print(sys.argv)"
    tree = ast.parse(source)
    rule = UnusedImportsRule({})
    issues = rule.check("dummy.py", tree, source)
    # os не используется -> 1 проблема
    assert len(issues) == 1
    assert "os" in issues[0].message


# ================== ExceptionHandlingRule ==================
def test_exception_handling_missing_try():
    source = "open('file.txt')"
    tree = ast.parse(source)
    rule = ExceptionHandlingRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 1
    assert issues[0].rule_name == "exception_handling"


def test_exception_handling_inside_try():
    source = "try:\n    open('file.txt')\nexcept:\n    pass"
    tree = ast.parse(source)
    rule = ExceptionHandlingRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 0


def test_exception_handling_other_call():
    source = "print('hello')"
    tree = ast.parse(source)
    rule = ExceptionHandlingRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 0


# ================== AssertUsageRule ==================
def test_assert_usage_detected():
    source = "assert True"
    tree = ast.parse(source)
    rule = AssertUsageRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 1
    assert issues[0].rule_name == "assert_usage"


def test_assert_usage_not_found_without_assert():
    source = "x = 5"
    tree = ast.parse(source)
    rule = AssertUsageRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 0


def test_assert_usage_in_function():
    source = "def foo():\n    assert True"
    tree = ast.parse(source)
    rule = AssertUsageRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 1


# ================== DangerousEvalRule ==================
def test_dangerous_eval_detected():
    source = "eval('1+1')"
    tree = ast.parse(source)
    rule = DangerousEvalRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 1
    assert issues[0].rule_name == "dangerous_eval"
    assert issues[0].severity == "ERROR"


def test_dangerous_exec_detected():
    source = "exec('import os')"
    tree = ast.parse(source)
    rule = DangerousEvalRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 1
    assert issues[0].rule_name == "dangerous_eval"


def test_dangerous_eval_not_triggered_on_normal_call():
    source = "print('eval')"
    tree = ast.parse(source)
    rule = DangerousEvalRule({})
    issues = rule.check("dummy.py", tree, source)
    assert len(issues) == 0