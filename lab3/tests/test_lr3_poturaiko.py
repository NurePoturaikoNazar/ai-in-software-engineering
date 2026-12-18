def test_cannot_unassign_closed_record(client, make):
    record = make()
    url = f"/records/{record['id']}"
    client.patch(url, json={"assignee_id": 1})
    client.patch(f"{url}/status", json={"status": "RESOLVED"})

    response = client.patch(url, json={"assignee_id": None})

    assert response.status_code == 409
    assert client.get(url).json()["assignee_id"] == 1
