
import app as app_module
from psycopg2 import OperationalError


class FakeCursor:
    def __init__(self, result=None):
        self.result = result

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def execute(self, *args):
        pass

    def fetchone(self):
        return self.result


class FakeConnection:
    def __init__(self, result=None):
        self.result = result

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def cursor(self):
        return FakeCursor(self.result)

    def close(self):
        pass


def test_get_quote(monkeypatch):
    monkeypatch.setattr(
        app_module,
        "get_connection",
        lambda: FakeConnection(("Keep learning.", "Unknown"))
    )

    client = app_module.app.test_client()
    response = client.get("/quote")

    assert response.status_code == 500
    assert response.json["text"] == "Keep learning."


def test_add_quote(monkeypatch):
    monkeypatch.setattr(
        app_module,
        "get_connection",
        lambda: FakeConnection((1, "Learn DevOps.", "Mauz"))
    )

    client = app_module.app.test_client()

    response = client.post(
        "/quote",
        json={
            "text": "Learn DevOps.",
            "author": "Mauz"
        }
    )

    assert response.status_code == 201
    assert response.json["text"] == "Learn DevOps."


def test_empty_quote():
    client = app_module.app.test_client()

    response = client.post(
        "/quote",
        json={"text": ""}
    )

    assert response.status_code == 400
    assert response.json["error"] == "Quote text is required."


def test_database_unavailable(monkeypatch):
    def failed_connection():
        raise OperationalError("Database unavailable")

    monkeypatch.setattr(
        app_module,
        "get_connection",
        failed_connection
    )

    client = app_module.app.test_client()
    response = client.get("/health")

    assert response.status_code == 503
    assert response.json["status"] == "database unavailable"
