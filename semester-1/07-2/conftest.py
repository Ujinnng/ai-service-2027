# conftest.py — 정답 확인용 테스트(tests/) 설정
# 어떤 main.py를 검사할지 --app 으로 고를 수 있어요 (기본값: starter/main.py)
#   python -m pytest -q                                  → starter/main.py (내 코드)
#   python -m pytest -q --app ai_answers/answer_a.py     → AI 답안 A
import importlib.util
import pathlib
import sys

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "starter"))   # database.py, models.py, security.py는 starter 것을 씀


def pytest_addoption(parser):
    parser.addoption("--app", default="starter/main.py", help="검사할 main.py 파일 경로")


@pytest.fixture(scope="session")
def app(request):
    path = ROOT / request.config.getoption("--app")
    spec = importlib.util.spec_from_file_location("app_under_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.app


# 테스트 전용 메모리 DB (파일을 만들지 않고, 테스트마다 비워요)
test_engine = create_engine(
    "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
)
TestSession = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


def override_get_db():
    db = TestSession()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client(app):
    from database import Base, get_db
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture
def db():
    s = TestSession()
    yield s
    s.close()


@pytest.fixture
def login_as(client):
    def _login(username, password="pw1234!"):
        client.post("/signup", json={"username": username, "password": password})
        r = client.post("/login", data={"username": username, "password": password})
        return {"Authorization": f"Bearer {r.json()['access_token']}"}
    return _login
