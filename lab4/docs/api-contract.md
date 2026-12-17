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
| 10 | POST `/records/{id}/triage` | порада AI, запис не змінюється | 200 | 404, 422 |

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

### 2.6. PATCH /records/{id}

Тіло: щонайменше одне з `title`, `description`, `priority`, `assignee_id`; поведінку відсутнього поля, null і змішаного запиту визначає requirements.md §7.

`{"assignee_id":2}` → 200, повний Record із `"assignee_id":2`.

Помилка 422 для `{"priority":"high","assignee_id":999}` — пріоритет не змінюється:

```json
{"detail":[{"loc":["body","assignee_id"],"msg":"Unknown user","type":"unknown_user"}]}
```

Помилка 409 для запису RESOLVED:

```json
{"detail":"Resolved record cannot be edited"}
```

### 2.7. PATCH /records/{id}/status

Тіло: `status` (обов’язкове). `{"status":"IN_PROGRESS"}` → 200, повний Record.

Помилка 409 для RESOLVED → NEW:

```json
{"detail":"Transition RESOLVED -> NEW is not allowed"}
```

### 2.8. POST /records/{id}/comments

Тіло: `author_id`, `text` (обидва обов’язкові).

```json
{"author_id":1,"text":"Оглянули лапу, записали до ветеринара."}
```

Відповідь 201:

```json
{"id":1,"record_id":1,"author_id":1,"text":"Оглянули лапу, записали до ветеринара.","created_at":"2026-12-17T09:45:00.000000Z"}
```

Помилка 422 для `{"author_id":1,"text":"   "}`:

```json
{"detail":[{"loc":["body","text"],"msg":"String should have at least 1 character","type":"string_too_short"}]}
```

### 2.9. GET /records/{id}/comments

`GET /records/1/comments` → 200, масив Comment у порядку створення; без коментарів — `[]`. Відсутній запис — 404.

### 2.10. POST /records/{id}/triage

Порада AI. Тіла немає. Правила — requirements.md §10, критерії — US-08. Запис не змінюється.

Відповідь 200:

```json
{"record_id":1,"suggestion":{"category":"health","priority":"medium","summary":"Кіт кульгає, але ходить і їсть. Огляд завтра."},"source":"mock","fallback_used":false,"error_code":null,"needs_review":true,"retrieved_card_ids":["C-HEALTH"],"latency_ms":0.4}
```

| Поле | Значення |
|---|---|
| `suggestion` | `category`: health, feeding, enclosure, other; `priority`: low, medium, high; `summary`: 1–160 символів |
| `source` | `llm`, `mock` або `rule_based` — звідки остаточна порада |
| `fallback_used`, `error_code` | `false` і `null` за успіху; інакше `true` і `timeout`, `invalid_output`, `unavailable` або `disabled` |
| `needs_review` | завжди `true` |
| `retrieved_card_ids` | картки, тексти яких передано провайдеру |
| `latency_ms` | час обробки, ≥ 0 |

Збій провайдера не є помилкою HTTP: повертається 200 із порадою за правилами. Відсутній запис — 404.
