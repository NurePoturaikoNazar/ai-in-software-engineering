"""Зріз B: часткове редагування, призначення, зміна статусу."""

import pytest

UNKNOWN_USER = {
    "detail": [{"loc": ["body", "assignee_id"], "msg": "Unknown user", "type": "unknown_user"}]
}


@pytest.fixture
def patch(client):
    def _patch(record, body, suffix=""):
        return client.patch(f"/records/{record['id']}{suffix}", json=body)

    return _patch


@pytest.fixture
def stored(client):
    return lambda record: client.get(f"/records/{record['id']}").json()


@pytest.fixture
def make_in(make, patch):
    """Створити запис і перевести його в потрібний статус."""

    def _make_in(status):
        record = make()
        if status != "NEW":
            response = patch(record, {"status": status}, "/status")
            assert response.status_code == 200, response.text
            record = response.json()
        return record

    return _make_in


@pytest.mark.parametrize(
    ("body", "changed"),
    [
        ({"title": "  Нова назва "}, {"title": "Нова назва"}),
        ({"title": "к" * 120}, {"title": "к" * 120}),
        ({"description": " новий опис "}, {"description": " новий опис "}),
        ({"description": ""}, {"description": ""}),
        ({"priority": "high"}, {"priority": "high"}),
        ({"priority": "medium"}, {}),
        ({"assignee_id": 2}, {"assignee_id": 2}),
    ],
)
def test_patch_changes_only_sent_fields(patch, make, stored, body, changed):
    other = make("Інший запис")
    record = make(description="Опис")
    response = patch(record, body)
    assert (response.status_code, response.json()) == (200, {**record, **changed})
    assert stored(record) == {**record, **changed}
    assert stored(other) == other


@pytest.mark.parametrize(
    "body",
    [
        {},
        {"title": None},
        {"description": None},
        {"priority": None},
        {"title": " ab "},
        {"title": "к" * 121},
        {"description": "о" * 2001},
        {"priority": "HIGH"},
        {"status": "RESOLVED"},
        {"color": "red"},
        {"priority": "high", "color": "red"},
    ],
)
def test_patch_invalid_body(patch, make, stored, body):
    record = make(description="Опис")
    assert patch(record, body).status_code == 422
    assert stored(record) == record


def test_patch_is_atomic(patch, make, stored):
    record = patch(make(), {"assignee_id": 1}).json()
    response = patch(record, {"priority": "high", "assignee_id": 999})
    assert (response.status_code, response.json()) == (422, UNKNOWN_USER)
    after = stored(record)
    assert (after["priority"], after["assignee_id"]) == ("medium", 1)
    assert after == record


@pytest.mark.parametrize(
    "body",
    [
        {"title": "Нова назва"},
        {"description": "Опис"},
        {"priority": "high"},
        {"priority": "medium"},
        {"assignee_id": 1},
        {"assignee_id": None},
    ],
)
def test_patch_resolved_conflict(patch, make_in, stored, body):
    record = make_in("RESOLVED")
    response = patch(record, body)
    assert response.status_code == 409
    assert response.json() == {"detail": "Resolved record cannot be edited"}
    assert stored(record) == record


def test_patch_missing_record(patch):
    response = patch({"id": 999}, {"priority": "high"})
    assert (response.status_code, response.json()) == (404, {"detail": "Record not found"})


@pytest.mark.parametrize(
    ("current", "requested"),
    [("NEW", "IN_PROGRESS"), ("NEW", "RESOLVED"), ("IN_PROGRESS", "RESOLVED")],
)
def test_status_allowed(patch, make_in, stored, current, requested):
    record = make_in(current)
    response = patch(record, {"status": requested}, "/status")
    assert (response.status_code, response.json()) == (200, {**record, "status": requested})
    assert stored(record) == {**record, "status": requested}


@pytest.mark.parametrize("status", ["NEW", "IN_PROGRESS", "RESOLVED"])
def test_status_repeat(patch, make_in, stored, status):
    record = make_in(status)
    response = patch(record, {"status": status}, "/status")
    assert (response.status_code, response.json()) == (200, record)
    assert stored(record) == record


@pytest.mark.parametrize(
    ("current", "requested"),
    [("RESOLVED", "NEW"), ("RESOLVED", "IN_PROGRESS"), ("IN_PROGRESS", "NEW")],
)
def test_status_forbidden(patch, make_in, stored, current, requested):
    record = make_in(current)
    response = patch(record, {"status": requested}, "/status")
    assert response.status_code == 409
    assert response.json() == {"detail": f"Transition {current} -> {requested} is not allowed"}
    assert stored(record) == record


@pytest.mark.parametrize(
    "body",
    [{}, {"status": None}, {"status": "DONE"}, {"status": "new"}, {"status": "RESOLVED", "x": 1}],
)
def test_status_invalid(patch, make, stored, body):
    record = make()
    assert patch(record, body, "/status").status_code == 422
    assert stored(record) == record


def test_status_missing_record(patch):
    response = patch({"id": 999}, {"status": "RESOLVED"}, "/status")
    assert (response.status_code, response.json()) == (404, {"detail": "Record not found"})


@pytest.mark.parametrize("user_id", [1, 2])
def test_assign_known(patch, make, stored, user_id):
    record = make()
    response = patch(record, {"assignee_id": user_id})
    assert (response.status_code, response.json()) == (200, {**record, "assignee_id": user_id})
    assert stored(record) == {**record, "assignee_id": user_id}


def test_unassign(patch, make, stored):
    record = make()
    assert patch(record, {"assignee_id": 1}).json()["assignee_id"] == 1
    response = patch(record, {"assignee_id": None})
    assert (response.status_code, response.json()) == (200, record)
    assert stored(record) == record


@pytest.mark.parametrize("user_id", [0, -1, 3, 2**63, "1", True, 1.0, 1.5])
def test_assign_invalid(patch, make, stored, user_id):
    record = patch(make(), {"assignee_id": 2}).json()
    response = patch(record, {"assignee_id": user_id})
    assert response.status_code == 422
    assert response.json()["detail"][0]["loc"][:2] == ["body", "assignee_id"]
    assert stored(record) == record


def test_error_precedence(patch, make_in, stored):
    missing, resolved = {"id": 999}, make_in("RESOLVED")
    assert patch(missing, {}).status_code == 422
    assert patch(missing, {"status": "DONE"}, "/status").status_code == 422
    assert patch(missing, {"assignee_id": 999}).status_code == 404
    assert patch(resolved, {"title": "ab"}).status_code == 422
    response = patch(resolved, {"assignee_id": 999})
    assert (response.status_code, response.json()) == (422, UNKNOWN_USER)
    assert stored(resolved) == resolved
