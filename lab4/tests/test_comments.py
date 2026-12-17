"""Зріз C: коментарі."""

import pytest


@pytest.mark.parametrize("status", ["NEW", "IN_PROGRESS", "RESOLVED"])
@pytest.mark.parametrize("length", [1, 1000])
def test_comment_created(client, make, status, length):
    other, record = make("Інший запис"), make()
    client.patch(f"/records/{record['id']}/status", json={"status": status})
    url = f"/records/{record['id']}/comments"
    response = client.post(url, json={"author_id": 2, "text": f" {'о' * length}\n"})
    assert response.status_code == 201
    comment = response.json()
    assert comment["created_at"].endswith("Z")
    assert {k: v for k, v in comment.items() if k != "created_at"} == {
        "id": 1,
        "record_id": record["id"],
        "author_id": 2,
        "text": "о" * length,
    }
    assert client.get(url).json() == [comment]
    assert client.get(f"/records/{other['id']}/comments").json() == []


@pytest.mark.parametrize(
    ("body", "field"),
    [
        ({"author_id": 1, "text": ""}, "text"),
        ({"author_id": 1, "text": " \n\t "}, "text"),
        ({"author_id": 1, "text": "о" * 1001}, "text"),
        ({"author_id": 1, "text": None}, "text"),
        ({"author_id": 1}, "text"),
        ({"author_id": 3, "text": "Огляд"}, "author_id"),
        ({"author_id": None, "text": "Огляд"}, "author_id"),
        ({"author_id": True, "text": "Огляд"}, "author_id"),
        ({"text": "Огляд"}, "author_id"),
        ({"author_id": 1, "text": "Огляд", "created_at": "2026-01-01T00:00:00Z"}, "created_at"),
    ],
)
def test_comment_invalid(client, make, body, field):
    url = f"/records/{make()['id']}/comments"
    response = client.post(url, json=body)
    assert response.status_code == 422
    assert [problem["loc"] for problem in response.json()["detail"]] == [["body", field]]
    assert client.get(url).json() == []


@pytest.mark.parametrize("author_id", [1, 3])
def test_comment_missing_record(client, author_id):
    body = {"author_id": author_id, "text": "Огляд"}
    assert client.post("/records/999/comments", json=body).status_code == 404
    assert client.get("/records/999/comments").status_code == 404


def test_comment_order(client, make):
    url = f"/records/{make()['id']}/comments"
    assert client.get(url).json() == []
    for author_id, text in [(2, "Перший"), (1, "Другий"), (2, "Третій")]:
        client.post(url, json={"author_id": author_id, "text": text})
    assert [c["text"] for c in client.get(url).json()] == ["Перший", "Другий", "Третій"]
