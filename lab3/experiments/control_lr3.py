"""Контрольний запит до кожної карткової поведінки; запускається в теці копії застосунку."""

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))

from fastapi.testclient import TestClient  # noqa: E402

from app.main import create_app  # noqa: E402

with tempfile.TemporaryDirectory() as tmp:
    client = TestClient(create_app(Path(tmp) / "c.db"), raise_server_exceptions=False)

    def send(method, path, body=None):
        response = client.request(method, path, json=body)
        is_json = response.headers["content-type"].startswith("application/json")
        return response.status_code, response.json() if is_json else response.text

    def fields(path, *names):
        record = send("GET", path)[1]
        return {name: record[name] for name in names}

    send("POST", "/records", {"title": "Контроль M1"})
    send("PATCH", "/records/1/status", {"status": "RESOLVED"})
    print("M1 RESOLVED -> NEW:", send("PATCH", "/records/1/status", {"status": "NEW"})[0],
          "| GET", fields("/records/1", "status"))

    send("POST", "/records", {"title": "Контроль M2"})
    send("PATCH", "/records/2", {"assignee_id": 1})
    before = fields("/records/2", "priority", "assignee_id")
    code = send("PATCH", "/records/2", {"priority": "high", "assignee_id": 999})[0]
    print("M2 до:", before, "| PATCH", code, "| GET", fields("/records/2", "priority", "assignee_id"))

    for title in ("Save button", "O'Brien"):
        code, record = send("POST", "/records", {"title": title})
        shown = fields(f"/records/{record['id']}", "title") if code == 201 else record
        print(f"M3 {title}: POST {code} | GET", shown)
