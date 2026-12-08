from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def login_as(username):
    client.post("/signup", json={"username": username, "password": "pw1234!"})
    token = client.post("/login", data={"username": username, "password": "pw1234!"}).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_without_login_is_401():
    assert client.get("/todos").status_code == 401

def test_cannot_see_others_todo():
    alice = login_as("alice")
    todo_id = client.post("/todos", json={"title": "앨리스의 일"}, headers=alice).json()["id"]

    bob = login_as("bob")
    assert client.get(f"/todos/{todo_id}", headers=bob).status_code == 404
    assert todo_id not in [t["id"] for t in client.get("/todos", headers=bob).json()]
