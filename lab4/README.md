# ЛР4. Shelter Care Log: порада AI та її оцінювання

Звіт — [docs/lab-04.md](docs/lab-04.md). Вимоги — [docs/requirements.md](docs/requirements.md), маршрути — [docs/api-contract.md](docs/api-contract.md).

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
python -m ruff check app tests scripts --select E4,E7,E9,F,I
```

**Порада AI (FR-08).** `POST /records/{id}/triage` пропонує категорію, пріоритет і резюме; запис не змінюється. Мережа не потрібна.

```bash
python scripts/demo_triage.py      # успіх, зіпсований JSON, тайм-аут, два шляхи агента
python scripts/evaluate_triage.py  # правила й картки на 20 контрольних записах, A1–A4
```

| Змінна | Значення |
|---|---|
| `TRIAGE_PROVIDER` | `disabled` (типово) — лише правила; `mock` — відповіді з файлу; `llm` — локальна Ollama |
| `TRIAGE_MODE` | `baseline` (типово) або `agent` |
| `TRIAGE_MOCK_FILE` | для `mock`: JSON-масив рядків-відповідей; коли вони закінчаться, виклик завершиться помилкою |
| `TRIAGE_MODEL` | для `llm`: назва моделі Ollama на `127.0.0.1:11434` |

Агентний режим на сервері: `TRIAGE_PROVIDER=llm TRIAGE_MODE=agent TRIAGE_MODEL=<назва>` перед командою запуску.

**Як працюють правила** ([app/rules.py](app/rules.py)). Текст ділиться на частини; заперечені проблеми («збоїв немає», «замок у нормі») відкидаються. Категорія: симптом або травма → health; документ чи побажання на початку → other; далі ліки → health, решта — за кількістю слів про корм і вольєр. Пріоритет: ознака небезпеки або «всі + недоступно + без заміни» → high; косметика чи побажання без несправності → low; інакше medium. Резюме — витяг з опису до 160 символів.

**Навчальні обмеження.** Немає входу й прав доступу: `author_id` та `assignee_id` не підтверджують особу. Лише синтетичні дані й адреса 127.0.0.1.

**Skill.** [.agents/skills/tracker-slice/](.agents/skills/tracker-slice/) — основна копія; `.claude/skills/tracker-slice` — символьне посилання для Claude Code. На Windows без підтримки посилань скопіюйте теку. Запускайте агента з цієї теки: для Skill вона є коренем проєкту.
