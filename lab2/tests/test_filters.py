"""Зріз D: предикати мікроексперименту та фільтрація списку."""

import pytest

from app.services import matches_priority, matches_status

RECORD = {"id": 1, "status": "NEW", "priority": "high"}


@pytest.mark.parametrize(("value", "expected"), [(None, True), ("NEW", True), ("RESOLVED", False)])
def test_matches_status(value, expected):
    record = dict(RECORD)
    assert matches_status(record, value) is expected
    assert record == RECORD


@pytest.mark.parametrize(("value", "expected"), [(None, True), ("high", True), ("low", False)])
def test_matches_priority(value, expected):
    record = dict(RECORD)
    assert matches_priority(record, value) is expected
    assert record == RECORD


@pytest.fixture
def four(client, make):
    """Чотири комбінації; назва описує статус і пріоритет."""
    for status in ("NEW", "RESOLVED"):
        for priority in ("low", "high"):
            record = make(f"{status} {priority}", priority=priority)
            client.patch(f"/records/{record['id']}/status", json={"status": status})


@pytest.mark.parametrize(
    ("query", "titles"),
    [
        ("", ["NEW low", "NEW high", "RESOLVED low", "RESOLVED high"]),
        ("?status=NEW", ["NEW low", "NEW high"]),
        ("?priority=high", ["NEW high", "RESOLVED high"]),
        ("?status=NEW&priority=high", ["NEW high"]),
        ("?prioriti=high", ["NEW low", "NEW high", "RESOLVED low", "RESOLVED high"]),
    ],
)
def test_filters(client, four, query, titles):
    response = client.get(f"/records{query}")
    assert response.status_code == 200
    assert [record["title"] for record in response.json()] == titles


@pytest.mark.parametrize(
    "query", ["?status=IN_PROGRESS", "?priority=medium", "?status=NEW&priority=medium"]
)
def test_filter_no_matches(client, four, query):
    response = client.get(f"/records{query}")
    assert (response.status_code, response.json()) == (200, [])


@pytest.mark.parametrize("query", ["?status=OPEN", "?status=new", "?priority=HIGH", "?priority="])
def test_filter_unknown_value(client, query):
    assert client.get(f"/records{query}").status_code == 422
