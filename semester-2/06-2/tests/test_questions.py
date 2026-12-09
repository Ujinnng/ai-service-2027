"""내 질문 기록 — 정답 확인용 테스트 (06-2)

service-2027/tests/ 에 복사해서 실행한다. conftest.py의 client, alice, bob을 그대로 쓴다.
1부 단계마다 테스트가 하나씩 대응한다.
"""
from conftest import TestingSession


# ② 저장하기: 로그인한 사람이 저장하면 201과 id를 돌려준다
def test_save_question_returns_201(client, alice):
    res = client.post("/questions", json={"text": "노트북 교체 주기는?"}, headers=alice)
    assert res.status_code == 201
    body = res.json()
    assert body["text"] == "노트북 교체 주기는?"
    assert isinstance(body["id"], int)


# ③ 다시 불러오기: 저장한 것이 다음 요청에서도 보인다
def test_saved_question_comes_back(client, alice):
    saved = client.post("/questions", json={"text": "연차는 며칠?"}, headers=alice).json()
    res = client.get("/questions", headers=alice)
    assert res.status_code == 200
    assert [q["text"] for q in res.json()] == ["연차는 며칠?"]
    assert client.get(f"/questions/{saved['id']}", headers=alice).json()["text"] == "연차는 며칠?"


# ③ 다시 불러오기: 내 것만 보인다
def test_list_only_mine(client, alice, bob):
    client.post("/questions", json={"text": "앨리스의 질문"}, headers=alice)
    client.post("/questions", json={"text": "밥의 질문"}, headers=bob)
    texts = [q["text"] for q in client.get("/questions", headers=bob).json()]
    assert "앨리스의 질문" not in texts


# ④ 서버를 껐다 켜도 남아 있다: 요청이 끝난 뒤 새 DB 세션(=다시 켠 서버)으로 열어 본다
def test_saved_in_db_seen_from_new_session(client, alice):
    from app.models import Question  # ②에서 만든 모델

    client.post("/questions", json={"text": "재택근무 신청 방법"}, headers=alice)
    db = TestingSession()
    try:
        assert [q.text for q in db.query(Question).all()] == ["재택근무 신청 방법"]
    finally:
        db.close()


# ⑤ 실패하는 경우 1: 토큰이 없으면 401
def test_questions_need_login(client, alice):
    saved = client.post("/questions", json={"text": "비밀번호 규칙"}, headers=alice).json()
    assert client.post("/questions", json={"text": "토큰 없이"}).status_code == 401
    assert client.get("/questions").status_code == 401
    assert client.get(f"/questions/{saved['id']}").status_code == 401


# ⑤ 실패하는 경우 2: 빈 값·너무 긴 값은 422
def test_empty_or_too_long_question_is_422(client, alice):
    assert client.post("/questions", json={"text": ""}, headers=alice).status_code == 422
    assert client.post("/questions", json={"text": "가" * 201}, headers=alice).status_code == 422
    assert client.post("/questions", json={"text": "가" * 200}, headers=alice).status_code == 201


# ⑤ 실패하는 경우 3: 남의 것·없는 것은 404
def test_other_users_question_is_404(client, alice, bob):
    saved = client.post("/questions", json={"text": "앨리스만 볼 질문"}, headers=alice).json()
    assert client.get(f"/questions/{saved['id']}", headers=bob).status_code == 404
    assert client.get("/questions/9999", headers=alice).status_code == 404
