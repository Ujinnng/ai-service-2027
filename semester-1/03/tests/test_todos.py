from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_get_todos():
    response = client.get("/todos")      # 1. 요청 보내기
    assert response.status_code == 200   # 2. 상태 코드 확인
    assert len(response.json()) == 3     # 3. 응답 내용 확인

def test_missing_todo_is_404():
    response = client.get("/todos/9999")
    assert response.status_code == 404
