# tests/test_memos_check.py — 정답 확인용 테스트 (8개)
# 올바른 구현은 8개 모두 통과해요. AI 답안은 각자 틀린 곳에서 빨간불이 켜져요.
from models import User


# ① 회원가입·로그인
def test_login_gives_token(client):
    client.post("/signup", json={"username": "alice", "password": "pw1234!"})
    r = client.post("/login", data={"username": "alice", "password": "pw1234!"})
    assert r.status_code == 200
    assert r.json()["token_type"] == "bearer"


# ② 저장하기
def test_create_memo_returns_201(client, login_as):
    alice = login_as("alice")
    r = client.post("/memos", json={"content": "우유 사기"}, headers=alice)
    assert r.status_code == 201
    assert r.json()["content"] == "우유 사기"


# ③ 다시 불러오기
def test_saved_memo_comes_back(client, login_as):
    alice = login_as("alice")
    client.post("/memos", json={"content": "우유 사기"}, headers=alice)
    contents = [m["content"] for m in client.get("/memos", headers=alice).json()]
    assert contents == ["우유 사기"]


def test_list_shows_only_mine(client, login_as):
    alice = login_as("alice")
    bob = login_as("bob")
    client.post("/memos", json={"content": "앨리스 비밀"}, headers=alice)
    client.post("/memos", json={"content": "밥 메모"}, headers=bob)
    contents = [m["content"] for m in client.get("/memos", headers=bob).json()]
    assert "앨리스 비밀" not in contents


# ⑤ 실패하는 경우
def test_no_token_is_401(client):
    assert client.get("/memos").status_code == 401
    assert client.post("/memos", json={"content": "몰래 쓰기"}).status_code == 401


def test_empty_content_is_422(client, login_as):
    alice = login_as("alice")
    assert client.post("/memos", json={"content": ""}, headers=alice).status_code == 422


def test_others_memo_is_404(client, login_as):
    alice = login_as("alice")
    memo_id = client.post("/memos", json={"content": "앨리스 비밀"}, headers=alice).json()["id"]
    bob = login_as("bob")
    assert client.get(f"/memos/{memo_id}", headers=bob).status_code == 404


# 비밀 정보: 비밀번호 원문이 DB에 없어야 해요
def test_password_is_not_stored_as_plain_text(client, db):
    client.post("/signup", json={"username": "alice", "password": "pw1234!"})
    stored = db.query(User).filter(User.username == "alice").first().hashed_password
    assert stored != "pw1234!"
    assert stored.startswith("$argon2")
