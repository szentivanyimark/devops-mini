import pytest
from app.main import create_app


@pytest.fixture
def client():
    return create_app().test_client()


def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.get_json()["status"] == "ok"


def test_create_and_list(client):
    r = client.post("/tasks", json={"title": "DevOps beadando"})
    assert r.status_code == 201
    assert r.get_json()["done"] is False
    assert len(client.get("/tasks").get_json()) == 1


def test_title_required(client):
    assert client.post("/tasks", json={"title": "  "}).status_code == 400


def test_complete(client):
    tid = client.post("/tasks", json={"title": "x"}).get_json()["id"]
    r = client.post(f"/tasks/{tid}/done")
    assert r.get_json()["done"] is True


def test_delete_and_404(client):
    tid = client.post("/tasks", json={"title": "x"}).get_json()["id"]
    assert client.delete(f"/tasks/{tid}").status_code == 204
    assert client.delete(f"/tasks/{tid}").status_code == 404
