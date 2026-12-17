"""T1: доповнення, які запропонував AI-асистент під час рев’ю T0 (це не власні сценарії учасників)."""

from concurrent.futures import ThreadPoolExecutor

import pytest

SQL_TEXT = ["O'Brien", "x'); DROP TABLE records;--", "a' || 'b", 'лапки " та `', "%_\\ ? :title"]


@pytest.mark.parametrize("text", SQL_TEXT)
def test_sql_metacharacters_are_data(client, make, text):
    """AC-01-04, AC-03-01, AC-06-01: текст дослівний у POST, PATCH і коментарі."""
    created = make(text, description=text)
    assert (created["title"], created["description"]) == (text, text)
    edited = make("Інший запис")
    url = f"/records/{edited['id']}"
    body = {"title": text, "description": text}
    assert client.patch(url, json=body).json() == {**edited, **body}
    comment = client.post(f"{url}/comments", json={"author_id": 1, "text": text}).json()
    assert comment["text"] == text
    assert client.get("/records").json() == [created, {**edited, **body}]
    assert client.get(f"{url}/comments").json() == [comment]


@pytest.mark.parametrize("raw", [b"", b"{", b"[]", b'{"title": "\\ud800 abc"}', b"\xff\xfe"])
def test_broken_body_is_422(client, raw):
    """AC-07-02: зіпсоване тіло не спричиняє 500 і не створює запису."""
    response = client.post("/records", content=raw, headers={"Content-Type": "application/json"})
    assert response.status_code == 422
    assert all(p.keys() == {"loc", "msg", "type"} for p in response.json()["detail"])
    assert client.get("/records").json() == []


def test_parallel_edits_do_not_lose_fields(client, make):
    """requirements.md §7: паралельні PATCH різних полів зберігаються обидва."""
    url = f"/records/{make()['id']}"
    with ThreadPoolExecutor(2) as pool:
        for i in range(15):
            changes = [{"title": f"Назва {i}"}, {"description": f"Опис {i}"}]
            codes = pool.map(lambda body: client.patch(url, json=body).status_code, changes)
            assert list(codes) == [200, 200]
            record = client.get(url).json()
            assert (record["title"], record["description"]) == (f"Назва {i}", f"Опис {i}")
