
from fastapi.testclient import TestClient
from api import app

client = TestClient(app)
HEADERS = {"X-API-Key": "test123"}


def test_list_tasks():
    r = client.get("/tasks", headers=HEADERS)
    assert r.status_code == 200


def test_create_task():
    r = client.post("/tasks", json={"title": "test task"}, headers=HEADERS)
    assert r.status_code == 201


def test_no_key_rejected():
    r = client.get("/tasks")
    assert r.status_code in (401, 403)


def test_complete_not_found():
    r = client.put("/tasks/99999/complete", headers=HEADERS)
    assert r.status_code == 404


def test_create_update():
    r = client.post("/updates", json={"member": "Madhu", "message": "test update"}, headers=HEADERS)
    assert r.status_code == 201


def test_list_updates():
    r = client.get("/updates", headers=HEADERS)
    assert r.status_code == 200


def test_delete_task():
    created = client.post("/tasks", json={"title": "delete me"}, headers=HEADERS)
    task_id = created.json()["id"]
    r = client.delete(f"/tasks/{task_id}", headers=HEADERS)
    assert r.status_code == 200


def test_delete_not_found():
    r = client.delete("/tasks/99999", headers=HEADERS)
    assert r.status_code == 404