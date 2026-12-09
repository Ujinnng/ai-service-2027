# tests/conftest.py — 테스트는 메모리 DB를 써요 (memo.db를 건드리지 않아요)
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from database import Base, get_db
from main import app

test_engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestSession = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


def override_get_db():
    db = TestSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture
def client():
    Base.metadata.drop_all(bind=test_engine)     # 테스트마다 빈 DB에서 시작
    Base.metadata.create_all(bind=test_engine)
    return TestClient(app)


@pytest.fixture
def login_as(client):
    def _login(username, password="pw1234!"):
        client.post("/signup", json={"username": username, "password": password})
        r = client.post("/login", data={"username": username, "password": password})
        return {"Authorization": f"Bearer {r.json()['access_token']}"}
    return _login


@pytest.fixture
def db():
    """DB 안을 직접 들여다볼 때 써요 (예: 비밀번호 칸에 무엇이 저장됐는지)."""
    s = TestSession()
    yield s
    s.close()
