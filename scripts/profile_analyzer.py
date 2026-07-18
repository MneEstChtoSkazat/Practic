#!/usr/bin/env python3
"""
Скрипт профилирования производительности анализатора.
Генерирует 100 синтетических Python-файлов, запускает анализ и замеряет время/память.
"""
import time
import os
import sys
import tempfile
import random
import tracemalloc
from pathlib import Path

# Добавляем корень проекта в sys.path, чтобы импортировать анализатор
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from analyzer.core import Analyzer

TEMPLATES = [
    # 1. Короткая функция с docstring
    "def short_ok():\n    \"\"\"Doc.\"\"\"\n    return 42\n",
    # 2. Длинная функция (нарушает function_length)
    "def long_bad():\n" + "    a = 1\n" * 55 + "    return a\n",
    # 3. Функция без docstring + eval
    "def danger():\n    eval('1+1')\n",
    # 4. Класс без docstring
    "class NoDoc:\n    pass\n",
    # 5. Неиспользуемый импорт
    "import os\n",
    # 6. Открытие файла без try
    "open('/tmp/test')\n",
    # 7. assert
    "assert True\n",
    # 8. Нормальная функция с docstring и использованием импорта
    "import sys\ndef use_sys():\n    \"\"\"Uses sys.\"\"\"\n    print(sys.version)\n",
    # 9. Сложная функция (if/for) – повышает цикломатическую сложность
    "def complex_one(x):\n    if x > 0:\n        for i in range(x):\n            if i % 2:\n                pass\n    return x\n",
    # 10. Комбинация нескольких правил в одном файле
    "import math\ndef no_doc():\n    eval('print(math.pi)')\n    open('/tmp/x')\n    assert True\n"
]

def generate_project(dest_dir: Path, num_files: int = 100):
    """Создаёт num_files .py файлов на основе случайных комбинаций шаблонов."""
    dest_dir.mkdir(parents=True, exist_ok=True)
    for i in range(num_files):
        # Выбираем от 1 до 5 случайных шаблонов
        chosen = random.choices(TEMPLATES, k=random.randint(1, 5))
        content = "\n".join(chosen)
        file_path = dest_dir / f"module_{i}.py"
        file_path.write_text(content, encoding="utf-8")
    return dest_dir

def main():
    # Создаём временную директорию для синтетического проекта
    with tempfile.TemporaryDirectory() as tmpdir:
        project_dir = Path(tmpdir) / "synthetic_project"
        print(f"Генерация 100 файлов в {project_dir}...")
        generate_project(project_dir, num_files=100)

        # Настройка профилирования
        tracemalloc.start()
        start_time = time.perf_counter()

        # Запуск анализатора с конфигурацией по умолчанию
        analyzer = Analyzer()  # использует analyzer/config.yaml
        results = analyzer.analyze_project(str(project_dir))
        analyzer.close()

        end_time = time.perf_counter()
        current_mem, peak_mem = tracemalloc.get_traced_memory()
        tracemalloc.stop()

        # Сбор статистики
        total_files = len(results)
        total_issues = sum(len(f['issues']) for f in results)
        total_time = end_time - start_time
        time_per_file = total_time / total_files if total_files else 0

        # Формируем отчёт
        report = [
            "Profile Results",
            "================",
            f"Total files analyzed: {total_files}",
            f"Total issues found: {total_issues}",
            f"Total time: {total_time:.4f} seconds",
            f"Average time per file: {time_per_file:.6f} seconds",
            f"Peak memory usage: {peak_mem / 1024:.2f} KiB",
        ]
        report_text = "\n".join(report)

        # Вывод в консоль
        print(report_text)

        # Сохранение в файл
        output_path = Path("profile_results.txt")
        output_path.write_text(report_text, encoding="utf-8")
        print(f"Report saved to {output_path}")

if __name__ == "__main__":
    main()