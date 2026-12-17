"""T1: AI-тести з reports/lr3/t-ai-draft.txt після рев’ю (рішення — docs/lab-03.md §3)."""

import pytest
from fastapi.testclient import TestClient

from app.main import create_app

MISSING_ID = 999
UNKNOWN_USER_ID = 999
USERS = [{"id": 1, "name": "Caretaker A"}, {"id": 2, "name": "Caretaker B"}]
LEAK_MARKERS = (
    "traceback",
    'file "',
    ".py",
    "/app/",
    "sqlite",
    "select ",
    "insert into",
    "constraint failed",
)


def add_comment(client, record_id, text="Оглянули лапу"):
    response = client.post(f"/records/{record_id}/comments", json={"author_id": 1, "text": text})
    assert response.status_code == 201, response.text
    return response.json()


def assert_stored(client, record, comments):
    """Повторний GET: у базі лише цей запис і лише ці коментарі."""
    for path, expected in (
        ("/records", [record]),
        (f"/records/{record['id']}", record),
        (f"/records/{record['id']}/comments", comments),
    ):
        response = client.get(path)
        assert response.status_code == 200, response.text
        assert response.json() == expected


def assert_safe_422(response, field, db_path):
    """422 називає поле й причину та не розкриває внутрішніх деталей."""
    assert response.status_code == 422, response.text
    [problem] = response.json()["detail"]
    assert problem.keys() == {"loc", "msg", "type"}
    assert problem["loc"] == ["body", field]
    assert isinstance(problem["msg"], str) and problem["msg"].strip()
    body = response.text.lower()
    leaked = [m for m in (*LEAK_MARKERS, db_path.name) if m in body]
    assert leaked == []


def test_title_with_apostrophe_is_verbatim(client, make):
    """AC-01-04. Після GET: один запис із назвою O'Brien, без коментарів."""
    record = make("O'Brien")
    assert record["title"] == "O'Brien"
    assert_stored(client, record, [])


def test_record_and_comment_survive_restart(client, db_path, make):
    """AC-07-01. Після GET: ті самі запис і коментар, два працівники."""
    record = make("Зламався замок")
    comment = add_comment(client, record["id"], "Замок замінено")
    assert comment["record_id"] == record["id"]
    assert comment["author_id"] == 1
    assert comment["text"] == "Замок замінено"

    restarted = TestClient(create_app(db_path))

    assert_stored(restarted, record, [comment])
    assert restarted.get("/users").json() == USERS


@pytest.mark.parametrize(
    ("method", "path", "body", "field"),
    [
        pytest.param(
            "POST",
            "/records",
            {"title": "Новий запис", "priority": "HIGH"},
            "priority",
            id="create-bad-priority",
        ),
        pytest.param(
            "PATCH",
            "/records/{id}",
            {"title": "ab", "description": "Не має зберегтися"},
            "title",
            id="edit-short-title",
        ),
        pytest.param(
            "PATCH",
            "/records/{id}/status",
            {"status": "DONE"},
            "status",
            id="status-unknown",
        ),
    ],
)
def test_rejected_request_is_safe_and_changes_nothing(
    client, db_path, make, method, path, body, field
):
    """AC-07-02. Після GET: початкові запис і коментар без змін."""
    record = make(description="Початковий опис")
    comment = add_comment(client, record["id"])

    response = client.request(method, path.format(id=record["id"]), json=body)

    assert_safe_422(response, field, db_path)
    assert_stored(client, record, [comment])


def test_comment_bad_body_before_missing_record(client, db_path):
    """AC-07-03: форму тіла перевірено раніше за наявність запису."""
    response = client.post(f"/records/{MISSING_ID}/comments", json={"author_id": 1})
    assert_safe_422(response, "text", db_path)


def test_unknown_comment_author_for_resolved_record(client, db_path, make):
    """AC-07-03. Після GET: RESOLVED і один початковий коментар."""
    path = f"/records/{make()['id']}"
    record = client.patch(f"{path}/status", json={"status": "RESOLVED"}).json()
    assert record["status"] == "RESOLVED"
    comment = add_comment(client, record["id"])

    response = client.post(f"{path}/comments", json={"author_id": UNKNOWN_USER_ID, "text": "Текст"})

    assert_safe_422(response, "author_id", db_path)
    assert_stored(client, record, [comment])
