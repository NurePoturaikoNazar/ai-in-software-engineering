Напиши один пакет тестів pytest для прогалин набору T0 сервісу Shelter Care Log (FastAPI + SQLite).

Прогалини:
1. AC-01-04 — назва з апострофом: тесту немає.
2. AC-07-01 — перезапуск: наявний тест перевіряє запис, але не коментар.
3. AC-07-02 — форма помилки й незмінність даних: перевірено лише коротку назву в POST /records.
4. AC-07-03 — порядок перевірок: не перевірено для маршруту коментарів.

Умови: не більше 8 нових випадків pytest разом із параметризацією; один новий файл tests/test_lr3_ai.py; наявні файли не змінювати; використати наявні фікстури client, make, db_path. Для кожного випадку вкажи критерій приймання й очікувані дані після повторного GET. Якщо правильне очікування суперечить поведінці сервісу, опиши розбіжність. Інструментів у тебе немає: поверни код і коротке пояснення.

## Критерії приймання
- **AC-01-04.** Given назва з апострофом `O'Brien`, When POST і GET, Then назва збігається дослівно.
- **AC-07-01.** Given запис із коментарем, When сервіс перезапущено з тим самим файлом БД, Then обидва читаються без змін, а довідник і далі має двох працівників.
- **AC-07-02.** Given некоректний запит, When сервіс його відхиляє, Then відповідь називає поле й причину без traceback, SQL і шляхів, а дані незмінні.
- **AC-07-03.** Given запит із кількома проблемами, When його оброблено, Then код визначає порядок §8: некоректне тіло для відсутнього запису — 422; невідомий працівник для відсутнього запису — 404; невідомий працівник для RESOLVED — 422.

## 8. Каталог результатів

Перевірки виконуються в такому порядку; повертається перша знайдена помилка (D-09).

| Крок | Перевірка | Результат у разі помилки | Код |
|---|---|---|---|
| 1 | форма входу: JSON, типи, межі, переліки, невідомі поля, порожній PATCH | некоректні дані, перелік полів і причин | 422 |
| 2 | запис існує | запис не знайдено | 404 |
| 3 | указаний працівник (`assignee_id`, `author_id`) є в довіднику | некоректні дані, указано поле | 422 |
| 4 | операція сумісна зі станом запису | конфлікт зі станом | 409 |

| Успішна операція | Код |
|---|---|
| створення запису або коментаря | 201 |
| читання, редагування, зміна статусу, повтор поточного статусу | 200 |
| фільтр без збігів | 200 і порожній список |

Жодна помилка не змінює збережених даних.


## API
# Shelter Care Log — API-контракт

Базова адреса: `http://127.0.0.1:8000`. Формат — JSON (UTF-8). Автентифікації немає.

Поля, межі та нормалізацію визначає [requirements.md](requirements.md) §5, переходи статусів — §6, правила PATCH — §7, порядок перевірок — §8. Тут лише їхнє відображення на HTTP.

## 1. Спільні домовленості

Межі `{id}` у шляху та поведінку невідомих query-параметрів визначає requirements.md §5.

**Схеми відповіді**

| Схема | Поля |
|---|---|
| User | `id`, `name` |
| Record | `id`, `title`, `description`, `status`, `priority`, `assignee_id`, `created_at` |
| Comment | `id`, `record_id`, `author_id`, `text`, `created_at` |

**Помилки** мають одне поле `detail`:

| Код | Коли | `detail` |
|---|---|---|
| 422 | requirements.md §8, кроки 1 і 3 | список об’єктів `loc` (шлях до поля), `msg` (причина), `type` |
| 404 | §8, крок 2 | рядок `Record not found` |
| 409 | §8, крок 4 | рядок із причиною конфлікту |

## 2. Маршрути

| # | Метод і шлях | Призначення | Успіх | Помилки |
|---|---|---|---|---|
| 1 | GET `/health` | перевірка запуску | 200 | — |
| 2 | GET `/users` | два працівники | 200 | — |
| 3 | POST `/records` | створити запис | 201 | 422 |
| 4 | GET `/records` | список, фільтри `status`, `priority` | 200 | 422 |
| 5 | GET `/records/{id}` | один запис | 200 | 404, 422 |
| 6 | PATCH `/records/{id}` | часткове редагування | 200 | 404, 409, 422 |
| 7 | PATCH `/records/{id}/status` | зміна статусу | 200 | 404, 409, 422 |
| 8 | POST `/records/{id}/comments` | додати коментар | 201 | 404, 422 |
| 9 | GET `/records/{id}/comments` | коментарі запису | 200 | 404, 422 |

### 2.1. GET /health

Відповідь 200: `{"status":"ok"}`

### 2.2. GET /users

Відповідь 200:

```json
[{"id":1,"name":"Caretaker A"},{"id":2,"name":"Caretaker B"}]
```

### 2.3. POST /records

Тіло: `title` (обов’язкове), `description`, `priority`.

```json
{"title":"Рекс кульгає на передню лапу","description":"Помітили під час ранкової прогулянки.","priority":"high"}
```

Відповідь 201:

```json
{"id":1,"title":"Рекс кульгає на передню лапу","description":"Помітили під час ранкової прогулянки.","status":"NEW","priority":"high","assignee_id":null,"created_at":"2026-12-17T09:30:00.000000Z"}
```

Помилка 422 для `{"title":"Ре"}`:

```json
{"detail":[{"loc":["body","title"],"msg":"String should have at least 3 characters","type":"string_too_short"}]}
```

### 2.4. GET /records

Query: `status` (NEW, IN_PROGRESS, RESOLVED), `priority` (low, medium, high); обидва необов’язкові, разом — логічне AND.

`GET /records?status=NEW&priority=high` → 200, масив Record у порядку створення; без збігів — `[]`. Невідоме значення, наприклад `priority=HIGH`, — 422.

### 2.5. GET /records/{id}

`GET /records/1` → 200, Record. `GET /records/999` → 404:

```json
{"detail":"Record not found"}
```


Коментар: POST /records/{id}/comments, тіло {"author_id": 1, "text": "..."}, 201; GET /records/{id}/comments — список.

## tests/conftest.py
```python
import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def db_path(tmp_path):
    return tmp_path / "test.db"


@pytest.fixture
def client(db_path):
    return TestClient(create_app(db_path))


@pytest.fixture
def make(client):
    """Створити запис через API й повернути його."""

    def _make(title="Рекс кульгає", **fields):
        response = client.post("/records", json={"title": title, **fields})
        assert response.status_code == 201, response.text
        return response.json()

    return _make
```

## Наявні пов’язані тести
```python
def test_data_survives_restart(client, db_path, make):
    record = make("Зламався замок")
    restarted = TestClient(create_app(db_path))
    assert restarted.get("/records").json() == [record]
    assert len(restarted.get("/users").json()) == 2


def test_error_shape(client):
    response = client.post("/records", json={"title": "ab"})
    assert response.status_code == 422
    [problem] = response.json()["detail"]
    assert problem.keys() == {"loc", "msg", "type"}
    assert problem["loc"] == ["body", "title"]
    assert client.get("/records/5").json() == {"detail": "Record not found"}


def test_error_precedence(patch, make_in, stored):
    missing, resolved = {"id": 999}, make_in("RESOLVED")
    assert patch(missing, {}).status_code == 422
    assert patch(missing, {"status": "DONE"}, "/status").status_code == 422
    assert patch(missing, {"assignee_id": 999}).status_code == 404
    assert patch(resolved, {"title": "ab"}).status_code == 422
    response = patch(resolved, {"assignee_id": 999})
    assert (response.status_code, response.json()) == (422, UNKNOWN_USER)
    assert stored(resolved) == resolved
```
