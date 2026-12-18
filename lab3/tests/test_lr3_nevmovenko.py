def test_closed_record_excluded_from_new_filter(client, make):
    first = make("Протікає кран")
    second = make("Зламався замок")
    client.patch(f"/records/{first['id']}/status", json={"status": "RESOLVED"})

    records = client.get("/records?status=NEW").json()

    assert len(records) == 1
    assert records[0]["id"] == second["id"]
