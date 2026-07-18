# Student Code Quality Analyzer

Ядро статического анализатора для проверки качества и безопасности студенческих проектов на Python. Инструмент автоматически находит нарушения семи критически важных правил, генерирует отчёт в JSON и сохраняет историю проверок в SQLite.

## Требования

- Python 3.8 или выше
- pip (менеджер пакетов Python)
- Git (для клонирования репозитория)

## Установка

1. Клонируйте репозиторий и перейдите в папку проекта:

   ```bash
   git clone https://github.com/yourusername/student-code-quality-analyzer.git
   cd student-code-quality-analyzer
   ```

2. Создайте и активируйте виртуальное окружение (рекомендуется), затем установите зависимости и сам пакет в режиме разработки:
   ```bash
   python -m venv venv
   source venv/bin/activate      # Linux / macOS
   venv\Scripts\activate         # Windows
   pip install -r requirements.txt
   pip install -e .
   ```

## Использование

Базовый запуск – анализ указанной директории с проектом:

```bash
analyze-code /путь/к/студенческому/проекту
```

### Указание своего файла конфигурации

```bash
analyze-code /путь/к/проекту --config my_rules.yaml
```

### Сохранение отчёта в другой файл

```bash
analyze-code /путь/к/проекту --output result.json
```

## Конфигурация (config.yaml)

Пример файла `analyzer/config.yaml`:

```yaml
database: "sqlite:///analysis.db"

rules:
missing_docstring:
  enabled: true
function_length:
  enabled: true
  max_lines: 50 # порог можно изменить
cyclomatic_complexity:
  enabled: true
  max_complexity: 10 # порог можно изменить
unused_imports:
  enabled: true
exception_handling:
  enabled: true
assert_usage:
  enabled: true
dangerous_eval:
  enabled: true
```

## Поддерживаемые правила

| Название                | Описание                                                                 | Параметры             |
| ----------------------- | ------------------------------------------------------------------------ | --------------------- |
| `missing_docstring`     | Проверяет наличие docstring у публичных функций и классов.               | нет                   |
| `function_length`       | Функции не должны быть длиннее указанного количества строк.              | `max_lines` (50)      |
| `cyclomatic_complexity` | Цикломатическая сложность по МакКейбу не должна превышать порог.         | `max_complexity` (10) |
| `unused_imports`        | Обнаруживает импорты, которые нигде не используются.                     | нет                   |
| `exception_handling`    | Требует, чтобы вызовы `open()`, `requests.get` и т.п. были внутри try.   | нет                   |
| `assert_usage`          | Предупреждает, что `assert` не должен использоваться в production-коде.  | нет                   |
| `dangerous_eval`        | Запрещает использование `eval()` и `exec()` из соображений безопасности. | нет                   |

## Пример вывода

### Консоль

Анализ завершён. Найдено 9 проблем в 1 файлах. Отчёт сохранён в report.json

### Содержимое report.json

```json
[
  {
    "file": "tests/fixtures/bad_project/example.py",
    "issues": [
      {
        "rule": "missing_docstring",
        "message": "FunctionDef \"bad_function\" не имеет docstring.",
        "line": 4,
        "severity": "WARNING"
      },
      {
        "rule": "dangerous_eval",
        "message": "Вызов eval() опасен. Избегайте использования.",
        "line": 5,
        "severity": "ERROR"
      }
    ]
  }
]
```

## Запуск тестов

Для проверки работоспособности выполните:

```bash
pytest tests/
```

## Запуск в Docker

Вы можете запускать анализатор без установки Python‑окружения – достаточно Docker.

1. Сборка образа

```bash
docker build -t code-analyzer .
```

2. Анализ проекта
   Монтируйте папку с исходным кодом в /data:

   ```bash
   docker run -v "$(pwd):/data" code-analyzer
   ```

Эта команда проанализирует все Python‑файлы в текущей директории и выведет сводку в консоль.

3. Сохранение отчёта
   Чтобы сохранить JSON‑отчёт в текущую папку, укажите путь к отчёту внутри контейнера:

   ```bash
   docker run -v "$(pwd):/data" code-analyzer /data --output /data/report.json
   ```

4. Использование своего конфигурационного файла
   Поместите my_rules.yaml в анализируемую папку и укажите его:

   ```bash
   docker run -v "$(pwd):/data" code-analyzer /data --config /data/my_rules.yaml
   ```

## Документация для разработчиков

Подробное руководство по расширению анализатора находится в файле [developer_guide.md](docs/developer_guide.md).

## Лицензия

Этот проект распространяется под лицензией MIT. Полный текст лицензии приведён в файле [LICENSE](LICENSE).
