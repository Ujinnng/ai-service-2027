# tests/test_subtask_suggestions.py
# 가정: 기준 앱의 tests/conftest.py에 client, alice, bob 픽스처가 있다.
# 추천 API는 app/main.py에 있으므로, 그 모듈이 가져온 ask_llm 이름을 가짜로 바꾼다.
from app import main


def _create_todo(client, headers, title="수행평가 발표 준비하기"):
    res = client.post("/todos", json={"title": title}, headers=headers)
    assert res.status_code in (200, 201)
    return res.json()["id"]


def test_valid_suggestion(monkeypatch, client, alice):
    todo_id = _create_todo(client, alice)
    monkeypatch.setattr(main, "ask_llm", lambda s, u: '{"subtasks": ["a", "b", "c"]}')
    res = client.post(f"/todos/{todo_id}/subtask-suggestions", headers=alice)
    assert res.status_code == 200
    assert res.json()["subtasks"] == ["a", "b", "c"]


def test_broken_llm_answer_is_502(monkeypatch, client, alice):
    todo_id = _create_todo(client, alice)
    monkeypatch.setattr(main, "ask_llm", lambda s, u: "죄송하지만 도와드릴 수 없어요.")
    assert client.post(f"/todos/{todo_id}/subtask-suggestions", headers=alice).status_code == 502


def test_wrong_count_is_502(monkeypatch, client, alice):
    todo_id = _create_todo(client, alice)
    monkeypatch.setattr(main, "ask_llm", lambda s, u: '{"subtasks": ["a"]}')
    assert client.post(f"/todos/{todo_id}/subtask-suggestions", headers=alice).status_code == 502


def test_other_users_todo_is_404(monkeypatch, client, alice, bob):
    todo_id = _create_todo(client, alice)
    monkeypatch.setattr(main, "ask_llm", lambda s, u: '{"subtasks": ["a", "b", "c"]}')
    assert client.post(f"/todos/{todo_id}/subtask-suggestions", headers=bob).status_code == 404
