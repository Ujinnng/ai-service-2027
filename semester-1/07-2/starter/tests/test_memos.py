# tests/test_memos.py — 단계마다 테스트를 하나씩 써요 (①은 예시로 채워 두었어요)


# ① 회원가입·로그인 → 토큰 받기
def test_login_gives_token(client):
    client.post("/signup", json={"username": "alice", "password": "pw1234!"})
    r = client.post("/login", data={"username": "alice", "password": "pw1234!"})
    assert r.status_code == 200
    assert r.json()["token_type"] == "bearer"


# ② 저장하기: 로그인한 사람이 메모를 보내면 201
# def test_create_memo_returns_201(client, login_as):


# ③ 다시 불러오기: 저장한 메모가 내 목록에 그대로 있다 / 남의 메모는 안 보인다
# def test_saved_memo_comes_back(client, login_as):
# def test_list_shows_only_mine(client, login_as):


# ⑤ 실패하는 경우: 토큰 없음 401 / 빈 내용 422 / 남의 메모 404
# def test_no_token_is_401(client):
# def test_empty_content_is_422(client, login_as):
# def test_others_memo_is_404(client, login_as):
