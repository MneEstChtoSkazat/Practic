import argparse
import json
from .core import Analyzer


def main():
    parser = argparse.ArgumentParser(description='Анализатор качества кода студенческих проектов')
    parser.add_argument('project_path', help='Путь к директории с проектом')
    parser.add_argument('--config', default=None, help='Путь к конфигурационному YAML')
    parser.add_argument('--output', default='report.json', help='Файл для сохранения отчёта')
    args = parser.parse_args()

    analyzer = Analyzer(args.config)
    results = analyzer.analyze_project(args.project_path)

    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    # Краткий вывод в консоль
    total_issues = sum(len(file['issues']) for file in results)
    print(f'Анализ завершён. Найдено {total_issues} проблем в {len(results)} файлах. Отчёт сохранён в {args.output}')
    analyzer.close()


if __name__ == '__main__':
    main()