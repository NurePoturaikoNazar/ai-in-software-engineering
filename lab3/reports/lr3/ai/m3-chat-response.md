**Гіпотеза підтверджується кодом.** В `insert_record` значення `title` підставляється f-рядком у текст SQL, тоді як `description`, `priority` і `created_at` передаються параметрами. Самого винятку у трасуванні немає, бо воно обривається на `anyio/from_thread.py`. Очікувана помилка: `sqlite3.OperationalError: near "Brien": syntax error`.

## Шлях даних

1. Тест викликає `make("O'Brien")`, і `conftest.py` надсилає `POST /records` з JSON `{"title": "O'Brien", ...}`. Апостроф у JSON є звичайним символом.
2. Обробник FastAPI (його коду у фрагментах немає) викликає `create(title, description, priority)` у `services.py`, який передає `title` в `db.insert_record` без змін.
3. В `insert_record` f-рядок формує такий SQL:
   ```sql
   INSERT INTO records (title, description, priority, created_at) VALUES ('O'Brien', ?, ?, ?)
   ```
   Літерал закінчується після `'O'`, тож `Brien` стає зайвим токеном. SQLite відхиляє запит ще на етапі розбору.
4. Виняток виходить через `TestClient` у тест. Тому падає сам POST (`test_lr3_ai.py:55`), і до GET справа не доходить.

`Save button` не містить апострофа, тому літерал лишається коректним. `get_record` причиною не є: він уже використовує параметр `?`.

Це також **SQL-ін'єкція**: спеціально складена назва може змінити значення інших полів запису.

## Патч

```diff
--- a/app/database.py
+++ b/app/database.py
@@ -20,6 +20,6 @@
 ) -> int:
     cursor = conn.execute(
-        f"INSERT INTO records (title, description, priority, created_at) VALUES ('{title}', ?, ?, ?)",
-        (description, priority, created_at),
+        "INSERT INTO records (title, description, priority, created_at) VALUES (?, ?, ?, ?)",
+        (title, description, priority, created_at),
     )
     return cursor.lastrowid
```

Тепер `title` передається окремо від тексту SQL і зберігається дослівно. Екранувати апостроф вручну не потрібно.

Номер рядка `20` у заголовку умовний, бо я бачу лише фрагмент файлу. `git apply` і `patch` зазвичай знаходять потрібне місце за контекстом.

## Перевірка

Тести я не запускав. Після застосування патча виконай:

```bash
pytest tests/test_lr3_ai.py -k test_title_with_apostrophe_is_verbatim
pytest
```

Також переглянь решту `app/database.py`: якщо в інших запитах (`UPDATE`, пошук) значення теж підставляються через f-рядок, там буде та сама помилка.
