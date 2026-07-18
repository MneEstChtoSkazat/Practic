from .base_rule import Issue, BaseRule
from .rule_missing_docstring import MissingDocstringRule
from .rule_function_length import FunctionLengthRule
from .rule_cyclomatic_complexity import CyclomaticComplexityRule
from .rule_unused_imports import UnusedImportsRule
from .rule_exception_handling import ExceptionHandlingRule
from .rule_assert_usage import AssertUsageRule
from .rule_dangerous_eval import DangerousEvalRule

__all__ = ['get_all_rules']

def get_all_rules(config):
    return [
        MissingDocstringRule(config.get('rules', {}).get('missing_docstring', {})),
        FunctionLengthRule(config.get('rules', {}).get('function_length', {})),
        CyclomaticComplexityRule(config.get('rules', {}).get('cyclomatic_complexity', {})),
        UnusedImportsRule(config.get('rules', {}).get('unused_imports', {})),
        ExceptionHandlingRule(config.get('rules', {}).get('exception_handling', {})),
        AssertUsageRule(config.get('rules', {}).get('assert_usage', {})),
        DangerousEvalRule(config.get('rules', {}).get('dangerous_eval', {}))
    ]