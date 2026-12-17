"""Збереження в SQLite: схема, транзакції, параметризовані запити."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

USERS = [(1, "Caretaker A"), (2, "Caretaker B")]

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS records (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'NEW'
        CHECK (status IN ('NEW', 'IN_PROGRESS', 'RESOLVED')),
    priority TEXT NOT NULL CHECK (priority IN ('low', 'medium', 'high')),
    assignee_id INTEGER REFERENCES users(id),
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS comments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    record_id INTEGER NOT NULL REFERENCES records(id),
    author_id INTEGER NOT NULL REFERENCES users(id),
    text TEXT NOT NULL,
    created_at TEXT NOT NULL
);
"""


@contextmanager
def transaction(db_path: Path) -> Iterator[sqlite3.Connection]:
    """Одна транзакція запису: commit після успіху, rollback після будь-якої помилки."""
    conn = sqlite3.connect(db_path, isolation_level=None)
    try:
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("BEGIN IMMEDIATE")
        try:
            yield conn
        except BaseException:
            conn.execute("ROLLBACK")
            raise
        conn.execute("COMMIT")
    finally:
        conn.close()


def init_db(db_path: Path) -> None:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    try:
        conn.executescript(SCHEMA)
        conn.executemany("INSERT OR IGNORE INTO users (id, name) VALUES (?, ?)", USERS)
        conn.commit()
    finally:
        conn.close()


def list_users(conn: sqlite3.Connection) -> list[dict]:
    return [dict(row) for row in conn.execute("SELECT * FROM users ORDER BY id")]


def user_exists(conn: sqlite3.Connection, user_id: int) -> bool:
    return any(user["id"] == user_id for user in list_users(conn))


def insert_record(
    conn: sqlite3.Connection, title: str, description: str, priority: str, created_at: str
) -> int:
    cursor = conn.execute(
        "INSERT INTO records (title, description, priority, created_at) VALUES (?, ?, ?, ?)",
        (title, description, priority, created_at),
    )
    return cursor.lastrowid


def get_record(conn: sqlite3.Connection, record_id: int) -> dict | None:
    row = conn.execute("SELECT * FROM records WHERE id = ?", (record_id,)).fetchone()
    return dict(row) if row else None


def list_records(conn: sqlite3.Connection) -> list[dict]:
    return [dict(row) for row in conn.execute("SELECT * FROM records ORDER BY id")]


def save_record(conn: sqlite3.Connection, record: dict) -> None:
    conn.execute(
        "UPDATE records SET title = :title, description = :description, status = :status,"
        " priority = :priority, assignee_id = :assignee_id WHERE id = :id",
        record,
    )


def insert_comment(
    conn: sqlite3.Connection, record_id: int, author_id: int, text: str, created_at: str
) -> dict:
    cursor = conn.execute(
        "INSERT INTO comments (record_id, author_id, text, created_at) VALUES (?, ?, ?, ?)",
        (record_id, author_id, text, created_at),
    )
    row = conn.execute("SELECT * FROM comments WHERE id = ?", (cursor.lastrowid,)).fetchone()
    return dict(row)


def list_comments(conn: sqlite3.Connection, record_id: int) -> list[dict]:
    rows = conn.execute("SELECT * FROM comments WHERE record_id = ? ORDER BY id", (record_id,))
    return [dict(row) for row in rows]
