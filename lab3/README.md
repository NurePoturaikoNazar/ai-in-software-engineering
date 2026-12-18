# ЛР3. Shelter Care Log: тестування, діагностика, безпека

Звіт — [docs/lab-03.md](docs/lab-03.md). Вимоги — [docs/requirements.md](docs/requirements.md), маршрути — [docs/api-contract.md](docs/api-contract.md).

Потрібен Python 3.13 або 3.14 (перевірено на 3.13.0, macOS, і 3.14.5, Windows). Усі команди виконуються **з цієї теки**.

```bash
python3.13 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
python -m pip install -r requirements-lock.txt
```

**Запуск.** База створюється автоматично в `data/app.db`.

```bash
python -m uvicorn app.main:create_app --factory --host 127.0.0.1 --port 8000
```

Swagger UI: <http://127.0.0.1:8000/docs>. Приклад:

```bash
curl -X POST http://127.0.0.1:8000/records -H "Content-Type: application/json" \
  -d '{"title": "Рекс кульгає", "priority": "high"}'
curl "http://127.0.0.1:8000/records?status=NEW&priority=high"
```

**Перевірка.** Тести працюють на тимчасових базах.

```bash
python -m pytest -q
python -m ruff check app tests experiments --select E4,E7,E9,F,I
python experiments/run_lr3.py      # метрики T0/T1, матриця мутацій, виправлення, Bandit
```

**Навчальні обмеження.** Немає входу й прав доступу: `author_id` та `assignee_id` не підтверджують особу. Лише синтетичні дані й адреса 127.0.0.1.

**Skill.** [.agents/skills/tracker-slice/](.agents/skills/tracker-slice/) — основна копія; `.claude/skills/tracker-slice` — символьне посилання для Claude Code. На Windows без підтримки посилань скопіюйте теку. Запускайте агента з цієї теки: для Skill вона є коренем проєкту.
