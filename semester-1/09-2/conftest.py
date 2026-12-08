# conftest.py
# 여기 있는 fixture는 같은 폴더의 모든 테스트에서 인자 이름으로 받아 쓸 수 있어요.
import pytest
from fastapi.testclient import TestClient

from main import app


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def alice():
    return {"Authorization": "Bearer alice-token"}
