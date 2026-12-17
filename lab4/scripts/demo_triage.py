"""Демонстрація ЛР4 без мережі: успіх, зіпсований JSON, тайм-аут і два шляхи агента.

Запуск: python scripts/demo_triage.py
"""

import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient  # noqa: E402

from app.main import create_app  # noqa: E402
from app.triage import MockLLM, Triage  # noqa: E402

INJURY = "Собака порізався об зламаний дріт клітки. Підтверджено сильну кровотечу."
ADVICE = {"category": "health", "priority": "high", "summary": "Собака порізався, є кровотеча."}
GOOD = json.dumps(ADVICE, ensure_ascii=False)
FINISH = json.dumps({"action": "finish", "suggestion": ADVICE}, ensure_ascii=False)
LOOKUP = '{"action":"lookup_card","card_id":"C-HEALTH"}'

SCENARIOS = [
    ("Базовий: правильна відповідь", "baseline", [GOOD]),
    ("Базовий: зіпсований JSON", "baseline", ["{"]),
    ("Базовий: тайм-аут", "baseline", [TimeoutError()]),
    ("Агент: завершує одразу", "agent", [FINISH]),
    ("Агент: читає одну картку", "agent", [LOOKUP, FINISH]),
    ("Агент: вдруге просить картку", "agent", [LOOKUP, LOOKUP]),
]

for name, mode, replies in SCENARIOS:
    with tempfile.TemporaryDirectory() as tmp:
        mock = MockLLM(*replies)
        client = TestClient(create_app(Path(tmp) / "demo.db", Triage(mock, "mock", mode)))
        body = {"title": "Травма", "description": INJURY}
        url = f"/records/{client.post('/records', json=body).json()['id']}"
        client.post(f"{url}/comments", json={"author_id": 1, "text": "Оглянули"})
        before = client.get(url).json(), client.get(f"{url}/comments").json()
        result = client.post(f"{url}/triage").json()
        same = before == (client.get(url).json(), client.get(f"{url}/comments").json())
        assert same
    print(f"\n== {name}\n{json.dumps(result, ensure_ascii=False)}")
    print(f"викликів: {len(mock.prompts)}; запис і коментарі незмінні: {same}")
