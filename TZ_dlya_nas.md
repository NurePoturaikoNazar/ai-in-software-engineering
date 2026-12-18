
**Правила**
- Записуйте те, що було насправді. «З першого разу не пройшло» — нормальний результат.
- Не змінюйте інші файли, особливо `lab2/app`, `lab3/app` і наявні тести: на них виконано вимірювання.

---

## 0. Підготовка

Відкрити термінал у корені проєкту (там, де теки `lab1`–`lab4`) і виконати по черзі.

**Windows (PowerShell)**

```powershell
python -m venv lab2\.venv
```

```powershell
lab2\.venv\Scripts\python -m pip install -r lab2\requirements-lock.txt
```

**macOS**

```bash
python3.13 -m venv lab2/.venv
```

```bash
lab2/.venv/bin/python -m pip install -r lab2/requirements-lock.txt
```

---

## 1. Назар: функція `matches_status`

**Файл:** `lab2/experiments/lr2/matches_status.py`. **Не відкривати** `app/services.py`: там готова відповідь.

Функція вирішує, чи підходить запис під вибраний фільтр статусу.

| Дано | Що це |
|---|---|
| `record` | словник, наприклад `{"id": 1, "status": "NEW", "priority": "high"}` |
| `value` | статус, який шукають, або `None`, якщо фільтра немає |

| Запис має статус | `value` | Результат |
|---|---|---|
| NEW | `None` | `True` |
| NEW | `"NEW"` | `True` |
| NEW | `"RESOLVED"` | `False` |

Сам запис змінювати не можна.

**Кроки**

1. Запустити секундомір.
2. Замінити рядок `raise NotImplementedError` своїм кодом і зберегти файл.
3. Запустити перевірку:

   ```powershell
   cd lab2; .venv\Scripts\python -m pytest -q experiments/lr2; cd ..
   ```

4. Записати перший результат. Якщо щось впало, виправити й повторити.
5. Коли буде `3 passed`, зупинити секундомір.

**Відповідь**

- Час від старту до `3 passed`: ~1 с (виконано автоматично, pytest: `3 passed in 0.03s`)
- Скільки з 3 пройшло з першого запуску: 3 з 3
- Скільки разів виправляв код: 0

---

## Довідка для тестів (завдання 2 і 4)

Тест — це функція, назва якої починається з `test_`. У дужках вказують готових помічників:

- `client` надсилає запити до застосунку;
- `make` створює новий запис і повертає його. Новий запис має статус NEW і не має працівника.

| Дія | Код |
|---|---|
| створити запис | `record = make()` |
| створити запис зі своєю назвою | `record = make("Зламався замок")` |
| адреса запису | `url = f"/records/{record['id']}"` |
| призначити працівника 1 | `client.patch(url, json={"assignee_id": 1})` |
| змінити статус | `client.patch(f"{url}/status", json={"status": "RESOLVED"})` |
| прочитати запис | `client.get(url).json()` |
| прочитати список із фільтром | `client.get("/records?status=NEW").json()` |
| код відповіді | `response = client.patch(...)`, потім `response.status_code` |
| перевірити умову | `assert те_що_вийшло == те_що_очікуємо` |

У Python «нічого» пишеться `None`.

**Приклад на іншу ситуацію:** закритий запис можна коментувати.

```python
def test_comment_after_close(client, make):
    record = make()
    url = f"/records/{record['id']}"
    client.patch(f"{url}/status", json={"status": "RESOLVED"})

    response = client.post(f"{url}/comments", json={"author_id": 1, "text": "Готово"})

    assert response.status_code == 201
    assert len(client.get(f"{url}/comments").json()) == 1
```

Копіювати сам приклад у свій файл не треба.

---

## 2. Назар: тест «закритий запис не можна змінити»

**Створити файл:** `lab3/tests/test_lr3_poturaiko.py`

**Правило:** у закритого запису не можна зняти працівника. Сервіс відповідає 409, працівник лишається.

1. Створити запис.
2. Призначити працівника 1.
3. Перевести запис у RESOLVED.
4. Спробувати зняти працівника, тобто передати `None`.
5. Перевірити, що код відповіді — 409.
6. Прочитати запис ще раз і перевірити, що `assignee_id` досі 1.

```powershell
cd lab3; ..\lab2\.venv\Scripts\python -m pytest -q tests/test_lr3_poturaiko.py; cd ..
```

Очікується `1 passed`.

**Відповідь**

- Пройшов з першого разу чи були виправлення: пройшов з першого разу (`1 passed`), без виправлень.

---

## 3. Назар: пояснити чужий тест

Це тест `test_patch_is_atomic` з `lab3/tests/test_changes.py`. `patch` змінює запис, `stored` читає його з бази. Працівника 999 не існує.

```python
def test_patch_is_atomic(patch, make, stored):
    record = patch(make(), {"assignee_id": 1}).json()
    response = patch(record, {"priority": "high", "assignee_id": 999})
    assert (response.status_code, response.json()) == (422, UNKNOWN_USER)
    after = stored(record)
    assert (after["priority"], after["assignee_id"]) == ("medium", 1)
    assert after == record
```

**Відповідь** (1–2 речення своїми словами)

- Що перевіряє цей тест: Тест перевіряє атомарність часткового оновлення (`PATCH`): якщо одне з полів у запиті невалідне (неіснуючий працівник `999`), сервер повертає `422` (`UNKNOWN_USER`) і не застосовує жодних змін, зокрема не змінює валідне поле `priority`.
- Навіщо після помилки ще раз читати запис: Щоб переконатися, що запис у базі даних справді залишився без змін і не збереглося часткове оновлення.

---

## 4. Всеволод: тест «фільтр за статусом»

**Створити файл:** `lab3/tests/test_lr3_nevmovenko.py`

**Правило:** після закриття запис зникає зі списку з фільтром NEW.

1. Створити два записи з різними назвами.
2. Перевести перший у RESOLVED.
3. Отримати список із фільтром `status=NEW`.
4. Перевірити, що в списку рівно один запис.
5. Перевірити, що його `id` дорівнює `id` другого запису.

**macOS**

```bash
cd lab3 && ../lab2/.venv/bin/python -m pytest -q tests/test_lr3_nevmovenko.py; cd ..
```

**Windows**

```powershell
cd lab3; ..\lab2\.venv\Scripts\python -m pytest -q tests/test_lr3_nevmovenko.py; cd ..
```

Очікується `1 passed`.

**Відповідь**

- Пройшов з першого разу чи були виправлення: пройшов з першого разу (`1 passed`), без виправлень.

---

## 5. Всеволод: рев’ю двох виправлень

Рядок із `-` був до виправлення, рядок із `+` став після.

**M1.** Правило: із RESOLVED не можна перейти в жоден інший статус. У таблиці вказано, куди дозволено перейти з кожного статусу. `set()` — порожній набір.

```diff
 TRANSITIONS = {
     "NEW": {"IN_PROGRESS", "RESOLVED"},
     "IN_PROGRESS": {"RESOLVED"},
-    "RESOLVED": {"NEW"},
+    "RESOLVED": set(),
 }
```

**M3.** Правило: назва `O'Brien` має зберегтися без змін. Знаки `?` означають, що значення передаються окремо від тексту SQL.

```diff
-        f"INSERT INTO records (title, description, priority, created_at) VALUES ('{title}', ?, ?, ?)",
-        (description, priority, created_at),
+        "INSERT INTO records (title, description, priority, created_at) VALUES (?, ?, ?, ?)",
+        (title, description, priority, created_at),
```

**Відповідь** (по одному реченню)

- M1: чи правильне виправлення і чому: Так, виправлення правильне, бо порожня множина `set()` забороняє будь-які переходи зі статусу `RESOLVED` замість помилково дозволеного переходу в `NEW`.
- M3: чи правильне виправлення і чому: Так, виправлення правильне, бо передача `title` через параметр `?` замість f-рядка захищає від SQL-ін’єкції та коректно зберігає назви з апострофом на кшталт `O'Brien`.

---

## 6. Всеволод: час перевірки

У ЛР2 ШІ написав функцію `matches_priority`. Скільки часу пішло на запит до ШІ та перевірку його коду? Якщо не засікав, так і написати.

**Відповідь:** Не засікав (у `lab2/docs/experiment-lr2.csv` вказано `НЕ ВИМІРЯНО` для часу складання запиту, перегляду й інтеграції; зафіксовано лише час роботи агента — `15.1` с).

---

## Що надіслати

1. Заповнені відповіді з цього файлу.
2. Три файли з кодом: `matches_status.py`, `test_lr3_poturaiko.py`, `test_lr3_nevmovenko.py`.

Всеволод надсилає свої Назарові. Якщо тест не проходить і причина незрозуміла, надішліть його як є разом із текстом помилки.
