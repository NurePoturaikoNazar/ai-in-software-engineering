# Зрізи Shelter Care Log

Правила тут не повторюються: лише посилання на docs/. Сценарії T розшифровано наприкінці файлу.

## A. Створення й читання
- Код (app/): main.py, database.py, schemas.py, services.py, routes.py
- Тести (tests/): conftest.py, test_records.py
- Читати: api-contract.md §1, §2.1–2.5; requirements.md §5, §8
- Критерії: AC-01-01…AC-01-05, AC-02-01, AC-02-05, AC-05-04, AC-07-01, AC-07-02
- Сценарії: T01, T02, T03, T13

## B. Зміни, стани, призначення
- Код (app/): schemas.py, services.py, routes.py
- Тести (tests/): test_changes.py
- Читати: api-contract.md §2.6–2.7; requirements.md §6, §7, §8
- Критерії: AC-03-01…AC-03-05, AC-04-01…AC-04-05, AC-05-01…AC-05-03, AC-07-03
- Сценарії: T07, T08, T09, T10, T14

## C. Коментарі
- Код (app/): schemas.py, services.py, routes.py, database.py
- Тести (tests/): test_comments.py
- Читати: api-contract.md §2.8–2.9; requirements.md §5.2, §5.4, §8
- Критерії: AC-06-01…AC-06-04
- Сценарії: T11, T12

## D. Фільтри
- Код (app/): services.py, routes.py
- Тести (tests/): test_filters.py
- Читати: api-contract.md §2.4; requirements.md §3 (FR-02)
- Критерії: AC-02-02…AC-02-04
- Сценарії: T04, T05, T06

## E. Рекомендація FR-08
- Код (app/): triage.py, services.py, routes.py; rules.py і data/category_cards.json заморожено для оцінювання — не змінювати
- Тести (tests/): test_triage.py
- Читати: api-contract.md §2.10; requirements.md §9 (US-08), §10
- Критерії: AC-08-01…AC-08-09
- Провайдер у тестах — лише MockLLM; мережа й реальна модель заборонені

## Сценарії методички ЛР2 → критерії
| T | Критерії | T | Критерії |
|---|---|---|---|
| T01 | AC-01-01 | T08 | AC-05-01…AC-05-03 |
| T02 | AC-01-02 | T09 | AC-04-01, AC-04-02 |
| T03 | AC-02-01, AC-02-05 | T10 | AC-04-03 |
| T04 | AC-02-02 (status), AC-02-03 | T11 | AC-06-01, AC-06-02 |
| T05 | AC-02-02 (priority), AC-02-04 | T12 | AC-06-01 (RESOLVED), AC-06-03 |
| T06 | AC-02-02 (обидва) | T13 | AC-07-01 |
| T07 | AC-03-01, AC-03-02 | T14 | AC-03-02 |
