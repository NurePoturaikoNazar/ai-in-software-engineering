Сервіс FastAPI + sqlite3. Тест test_title_with_apostrophe_is_verbatim (AC-01-04: назва O'Brien після POST і GET збігається дослівно) падає; з назвою Save button усе працює. Підтвердь або спростуй гіпотезу, опиши шлях даних і поверни мінімальний патч реалізації у форматі unified diff (шляхи a/app/..., b/app/...). Тести не змінюй. Інструментів у тебе немає.

Гіпотеза: назва потрапляє в текст SQL, а не передається параметром, тому апостроф закриває рядковий літерал.

```
=================================== FAILURES ===================================
____________________ test_title_with_apostrophe_is_verbatim ____________________
tests/test_lr3_ai.py:55: in test_title_with_apostrophe_is_verbatim
    record = make("O'Brien")
             ^^^^^^^^^^^^^^^
tests/conftest.py:22: in _make
    response = client.post("/records", json={"title": title, **fields})
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
./.venv/lib/python3.13/site-packages/httpx/_client.py:1144: in post
    return self.request(
./.venv/lib/python3.13/site-packages/starlette/testclient.py:518: in request
    return super().request(
./.venv/lib/python3.13/site-packages/httpx/_client.py:825: in request
    return self.send(request, auth=auth, follow_redirects=follow_redirects)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
./.venv/lib/python3.13/site-packages/httpx/_client.py:928: in send
    raise exc
./.venv/lib/python3.13/site-packages/httpx/_client.py:922: in send
    response.read()
./.venv/lib/python3.13/site-packages/httpx/_models.py:881: in read
    self._content = b"".join(self.iter_bytes())
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^
./.venv/lib/python3.13/site-packages/httpx/_models.py:897: in iter_bytes
    for raw_bytes in self.iter_raw():
                     ^^^^^^^^^^^^^^^
./.venv/lib/python3.13/site-packages/httpx/_models.py:951: in iter_raw
    for raw_stream_bytes in self.stream:
                            ^^^^^^^^^^^
./.venv/lib/python3.13/site-packages/httpx/_client.py:153: in __iter__
    for chunk in self._stream:
                 ^^^^^^^^^^^^
./.venv/lib/python3.13/site-packages/starlette/testclient.py:384: in iter_body
    exit_stack.close()
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/contextlib.py:627: in close
    self.__exit__(None, None, None)
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/contextlib.py:619: in __exit__
    raise exc
/Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/contextlib.py:604: in __exit__
    if cb(*exc_details):
       ^^^^^^^^^^^^^^^^
./.venv/lib/python3.13/site-packages/starlette/testclient.py:399: in close_app
    raise exception
./.venv/lib/python3.13/site-packages/anyio/from_thread.py:272: in _call_func
    retval = await retval_or_awaitable
             ^^^^^^^^^^^^^^^^^^^^^^^^^
```

app/database.py (фрагмент):
```python
def insert_record(
    conn: sqlite3.Connection, title: str, description: str, priority: str, created_at: str
) -> int:
    cursor = conn.execute(
        f"INSERT INTO records (title, description, priority, created_at) VALUES ('{title}', ?, ?, ?)",
        (description, priority, created_at),
    )
    return cursor.lastrowid


def get_record(conn: sqlite3.Connection, record_id: int) -> dict | None:
    row = conn.execute("SELECT * FROM records WHERE id = ?", (record_id,)).fetchone()
    return dict(row) if row else None


```
app/services.py (фрагмент):
```python
    def create(self, title: str, description: str, priority: str) -> dict:
        with db.transaction(self.db_path) as conn:
            record_id = db.insert_record(conn, title, description, priority, now())
            return db.get_record(conn, record_id)

```
