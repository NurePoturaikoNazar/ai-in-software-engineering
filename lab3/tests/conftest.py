import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def db_path(tmp_path):
    return tmp_path / "test.db"


@pytest.fixture
def client(db_path):
    return TestClient(create_app(db_path))


@pytest.fixture
def make(client):
    """Створити запис через API й повернути його."""

    def _make(title="Рекс кульгає", **fields):
        response = client.post("/records", json={"title": title, **fields})
        assert response.status_code == 201, response.text
        return response.json()

    return _make
