import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


@pytest.mark.parametrize("title, expected", [
    ("숙제", 201),
    ("", 422),
    ("a" * 100, 201),
    ("a" * 101, 422),
])
def test_title_rules(title, expected):
    assert client.post("/todos", json={"title": title}).status_code == expected
