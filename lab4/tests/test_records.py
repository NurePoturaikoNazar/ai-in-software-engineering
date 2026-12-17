"""Зріз A: створення, читання, збереження."""

from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from app.main import create_app


def test_health(client):
    response = client.get("/health")
    assert (response.status_code, response.json()) == (200, {"status": "ok"})


def test_users(client):
    response = client.get("/users")
    assert response.status_code == 200
    assert response.json() == [
        {"id": 1, "name": "Caretaker A"},
        {"id": 2, "name": "Caretaker B"},
    ]


def test_create_defaults(client):
    response = client.post("/records", json={"title": "Рекс кульгає"})
    assert response.status_code == 201
    record = response.json()
    created_at = record.pop("created_at")
    assert record == {
        "id": 1,
        "title": "Рекс кульгає",
        "description": "",
        "status": "NEW",
        "priority": "medium",
        "assignee_id": None,
    }
    assert created_at.endswith("Z")
    assert datetime.fromisoformat(created_at).tzinfo is not None


@pytest.mark.parametrize(("length", "code"), [(2, 422), (3, 201), (120, 201), (121, 422)])
def test_title_boundaries(client, length, code):
    title = "к" * length
    response = client.post("/records", json={"title": f"  {title}\t"})
    assert response.status_code == code
    assert [r["title"] for r in client.get("/records").json()] == ([title] if code == 201 else [])


@pytest.mark.parametrize(
    "extra",
    [
        {"id": 7},
        {"status": "RESOLVED"},
        {"created_at": "2026-01-01T00:00:00Z"},
        {"assignee_id": 1},
        {"category": "health"},
    ],
)
def test_create_rejects_extra_fields(client, extra):
    response = client.post("/records", json={"title": "Рекс кульгає", **extra})
    assert response.status_code == 422
    assert client.get("/records").json() == []


def test_description_and_priority(client):
    description = " " + "о" * 1998 + " "
    body = {"title": "Опис", "description": description, "priority": "high"}
    record = client.post("/records", json=body).json()
    assert client.get(f"/records/{record['id']}").json()["description"] == description
    assert record["priority"] == "high"
    for bad in ({"description": "о" * 2001}, {"priority": None}, {"priority": "HIGH"}):
        assert client.post("/records", json={"title": "Опис", **bad}).status_code == 422
    assert len(client.get("/records").json()) == 1


def test_list_and_detail(client, make):
    records = [make("Рекс кульгає"), make("Закінчився корм", priority="high")]
    assert client.get("/records").json() == records
    for record in records:
        response = client.get(f"/records/{record['id']}")
        assert (response.status_code, response.json()) == (200, record)


@pytest.mark.parametrize(
    ("record_id", "code"), [(999, 404), (0, 422), (-1, 422), ("abc", 422), (2**63, 422)]
)
def test_missing_record(client, record_id, code):
    assert client.get(f"/records/{record_id}").status_code == code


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
