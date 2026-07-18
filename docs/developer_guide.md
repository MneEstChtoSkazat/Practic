## 1. Создание класса правила

Все правила находятся в пакете `analyzer/rules/`. Создайте новый файл с именем, соответствующим вашему правилу, например `rule_no_single_letter_vars.py`.

```python
# analyzer/rules/rule_no_single_letter_vars.py
import ast
from .base_rule import BaseRule, Issue

class NoSingleLetterVariablesRule(BaseRule):
    """Запрещает использование однобуквенных имён переменных (кроме '_')."""
    def check(self, file_path: str, tree: ast.AST, source: str) -> list:
        issues = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
                # Проверяем только присваивания (Store), исключаем '_'
                if len(node.id) == 1 and node.id != '_':
                    issues.append(Issue(
                        rule_name='no_single_letter_vars',
                        message=f'Имя переменной "{node.id}" состоит из одной буквы.',
                        line=node.lineno,
                        severity='WARNING'
                    ))
        return issues
```

## 2. Регистрация правила

Откройте файл `analyzer/rules/__init__.py`. Добавьте импорт нового класса и зарегистрируйте его в функции `get_all_rules`.

```python
from .rule_no_single_letter_vars import NoSingleLetterVariablesRule

def get_all_rules(config):
    return [
        # ... существующие правила
        NoSingleLetterVariablesRule(config.get('rules', {}).get('no_single_letter_vars', {})),
    ]
```

## 3. Конфигурация правила

В файле `analyzer/config.yaml` добавьте секцию для нового правила. По умолчанию правило будет включено, но его можно отключить через `enabled: false`.

```yaml
rules:
  # ... остальные правила
  no_single_letter_vars:
    enabled: true
```

## 4. Написание unit-тестов

Создайте или дополните файл `tests/test_rules_unit.py`. Для каждого правила рекомендуется делать минимум два теста: позитивный (нарушение обнаружено) и негативный (нет ложных срабатываний).

```python
import ast
from analyzer.rules.rule_no_single_letter_vars import NoSingleLetterVariablesRule

def test_single_letter_variable_detected():
    source = "x = 5"
    tree = ast.parse(source)
    rule = NoSingleLetterVariablesRule({})
    issues = rule.check("test.py", tree, source)
    assert len(issues) == 1
    assert issues[0].rule_name == "no_single_letter_vars"
    assert issues[0].line == 1

def test_single_letter_variable_allowed_underscore():
    source = "_ = 'ignored'"
    tree = ast.parse(source)
    rule = NoSingleLetterVariablesRule({})
    issues = rule.check("test.py", tree, source)
    assert len(issues) == 0

def test_single_letter_variable_not_triggered_for_long_names():
    source = "valid_name = 10"
    tree = ast.parse(source)
    rule = NoSingleLetterVariablesRule({})
    issues = rule.check("test.py", tree, source)
    assert len(issues) == 0
```

## 5. Обновление документации

После добавления правила обновите следующие файлы:

- **README.md**: добавьте строку в таблицу правил с названием, описанием и параметрами.
- **docs/rule_traceability.md**: если правило связано со стандартом (CWE/ISO), укажите это.
- **docs/verification_report.md**: при следующей верификации учтите новое правило.

Пример записи в таблице `README.md`:

| Название                | Описание                                              | Параметры |
| ----------------------- | ----------------------------------------------------- | --------- |
| `no_single_letter_vars` | Запрещает однобуквенные имена переменных (кроме `_`). | нет       |

## 6. Проверка работоспособности

Установите пакет заново (если требуется) и проанализируйте тестовый проект, чтобы убедиться, что правило активировано:

```bash
pip install -e .
analyze-code tests/fixtures/bad_project --config analyzer/config.yaml
```

## 7. Общие советы

- Используйте `ast.walk(tree)` для обхода всех узлов или целенаправленно ищите нужные конструкции.
- В методе `check` можно анализировать как AST, так и исходный код (`source`).
- Для сложных проверок кэшируйте промежуточные результаты, если нужно многократно обходить дерево.
- Следите за производительностью: избегайте избыточных операций внутри обхода.

Теперь вы можете легко добавлять новые правила в анализатор, следуя этому шаблону.
