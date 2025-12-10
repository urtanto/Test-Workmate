# Performance Reporting

Утилита формирует отчеты на основе CSV-файлов о сотрудниках. Архитектура расширяема: новые отчеты добавляются через отдельные классы и регистрацию в реестре.

## Запуск

1. Создайте и активируйте окружение (опционально): `python3 -m venv .venv && source .venv/bin/activate`
2. Установите зависимости: `pip install -r requirements.txt`
3. Запуск из корня репозитория:  
   `python main.py --files test-data/employees1.csv test-data/employees2.csv --report performance`

## Тесты

- Запуск тестов: `pytest`
- Запуск с покрытием: `pytest --cov=src --cov-report=term-missing`

## Как добавить новый отчет

1. Создайте класс, наследующий `Report`, например в `src/reports/new_report.py`.
2. Реализуйте `name` и метод `generate`, возвращающий `ReportResult`.
3. Зарегистрируйте отчет в `build_registry` внутри `src/cli.py`.
4. Запустите: `python main.py --files ... --report <имя_отчета>`.
