"""Демонстрація ЛР2: справжній сервер, тимчасова база, перезапуск посередині.

Запуск із теки lab2: python scripts/demo.py
"""

import json
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from contextlib import contextmanager
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORT = 8017
BASE = f"http://127.0.0.1:{PORT}"


def call(method, path, body=None, expect=200, quiet=False):
    data = None if body is None else json.dumps(body).encode()
    request = urllib.request.Request(
        BASE + path, data, {"Content-Type": "application/json"}, method=method
    )
    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            status, text = response.status, response.read().decode()
    except urllib.error.HTTPError as error:
        status, text = error.code, error.read().decode()
    if not quiet:
        sent = "" if body is None else " " + json.dumps(body, ensure_ascii=False)
        print(f"{method} {path}{sent}\n  {status} {json.dumps(json.loads(text), ensure_ascii=False)}")
    assert status == expect, (method, path, status, text)
    return json.loads(text)


@contextmanager
def server(cwd):
    """База data/app.db створюється в cwd, тому робочої бази проєкту демонстрація не торкається."""
    command = [sys.executable, "-m", "uvicorn", "app.main:create_app", "--factory"]
    command += ["--app-dir", str(ROOT), "--host", "127.0.0.1", "--port", str(PORT)]
    command += ["--log-level", "warning"]
    started = time.monotonic()
    process = subprocess.Popen(command, cwd=cwd, stderr=subprocess.DEVNULL)
    try:
        while True:
            assert process.poll() is None, f"сервер не запустився; чи вільний порт {PORT}?"
            try:
                call("GET", "/health", quiet=True)
                break
            except urllib.error.URLError:
                assert time.monotonic() - started < 10, "NFR-01: немає відповіді за 10 с"
                time.sleep(0.05)
        print(f"# сервер відповів за {time.monotonic() - started:.2f} с")
        yield
    finally:
        process.terminate()
        process.wait(timeout=10)


def main():
    with tempfile.TemporaryDirectory() as cwd:
        with server(cwd):
            body = {"title": "Рекс кульгає", "description": "Вольєр 4", "priority": "high"}
            path = f"/records/{call('POST', '/records', body, 201)['id']}"
            call("POST", "/records", {"title": "Фото для сайту", "priority": "low"}, 201)
            call("PATCH", path, {"assignee_id": 1})
            call("POST", f"{path}/comments", {"author_id": 1, "text": "Оглянули лапу"}, 201)
            call("PATCH", f"{path}/status", {"status": "RESOLVED"})
            call("PATCH", f"{path}/status", {"status": "NEW"}, 409)
            found = call("GET", "/records?status=RESOLVED&priority=high")
            assert [f"/records/{r['id']}" for r in found] == [path]
            before = call("GET", path), call("GET", f"{path}/comments")
        print("# перезапуск")
        with server(cwd):
            assert (call("GET", path), call("GET", f"{path}/comments")) == before
        print("# дані після перезапуску збігаються")
        with server(cwd):
            pass


if __name__ == "__main__":
    main()
