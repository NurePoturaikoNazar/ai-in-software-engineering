"""Бізнес-правила журналу (docs/requirements.md §6–§8)."""

from datetime import UTC, datetime
from pathlib import Path

from app import database as db
from app.triage import Triage

# Дозволені зміни статусу (§6); повтор поточного статусу — успіх без змін.
TRANSITIONS = {
    "NEW": {"IN_PROGRESS", "RESOLVED"},
    "IN_PROGRESS": {"RESOLVED"},
    "RESOLVED": set(),
}


class NotFound(Exception):
    pass


class UnknownUser(Exception):
    """Аргумент — назва поля з невідомим працівником."""


class Conflict(Exception):
    """Аргумент — причина конфлікту зі станом запису."""


def now() -> str:
    return datetime.now(UTC).isoformat(timespec="microseconds").replace("+00:00", "Z")


def matches_status(record: dict, value: str | None) -> bool:
    """None означає «не фільтрувати»; інакше — точна рівність статусу."""
    # Тимчасово: написав AI. Замінити власним варіантом з experiments/lr2/ (без AI).
    return value is None or record["status"] == value


def matches_priority(record: dict, value: str | None) -> bool:
    """None означає «не фільтрувати»; інакше — точна рівність пріоритету."""
    return value is None or record["priority"] == value


class RecordService:
    def __init__(self, db_path: Path, triage: Triage):
        self.db_path = db_path
        self.triage = triage

    def users(self) -> list[dict]:
        with db.transaction(self.db_path) as conn:
            return db.list_users(conn)

    def create(self, title: str, description: str, priority: str) -> dict:
        with db.transaction(self.db_path) as conn:
            record_id = db.insert_record(conn, title, description, priority, now())
            return db.get_record(conn, record_id)

    def records(self, status: str | None = None, priority: str | None = None) -> list[dict]:
        with db.transaction(self.db_path) as conn:
            rows = db.list_records(conn)
        return [r for r in rows if matches_status(r, status) and matches_priority(r, priority)]

    def get(self, record_id: int) -> dict:
        with db.transaction(self.db_path) as conn:
            return self._existing(conn, record_id)

    def edit(self, record_id: int, changes: dict) -> dict:
        with db.transaction(self.db_path) as conn:
            record = self._existing(conn, record_id)
            assignee_id = changes.get("assignee_id")
            if assignee_id is not None and not db.user_exists(conn, assignee_id):
                raise UnknownUser("assignee_id")
            if record["status"] == "RESOLVED":
                raise Conflict("Resolved record cannot be edited")
            record.update(changes)
            db.save_record(conn, record)
            return record

    def set_status(self, record_id: int, status: str) -> dict:
        with db.transaction(self.db_path) as conn:
            record = self._existing(conn, record_id)
            current = record["status"]
            if status == current:
                return record
            if status not in TRANSITIONS[current]:
                raise Conflict(f"Transition {current} -> {status} is not allowed")
            record["status"] = status
            db.save_record(conn, record)
            return record

    def add_comment(self, record_id: int, author_id: int, text: str) -> dict:
        with db.transaction(self.db_path) as conn:
            self._existing(conn, record_id)
            if not db.user_exists(conn, author_id):
                raise UnknownUser("author_id")
            return db.insert_comment(conn, record_id, author_id, text, now())

    def comments(self, record_id: int) -> list[dict]:
        with db.transaction(self.db_path) as conn:
            self._existing(conn, record_id)
            return db.list_comments(conn, record_id)

    def advise(self, record_id: int) -> dict:
        record = self.get(record_id)  # транзакцію вже закрито: виклик провайдера базу не блокує
        return {"record_id": record_id, **self.triage.advise(record["title"], record["description"])}

    def _existing(self, conn, record_id: int) -> dict:
        record = db.get_record(conn, record_id)
        if record is None:
            raise NotFound
        return record
