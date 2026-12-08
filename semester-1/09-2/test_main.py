# test_main.py
from fastapi.testclient import TestClient

import classifier
from main import app

client = TestClient(app)
alice = {"Authorization": "Bearer alice-token"}


def test_category_suggestion(monkeypatch):
    monkeypatch.setattr(classifier, "predict_category", lambda title: "공부")
    res = client.post("/todos/category-suggestion", json={"title": "수학 숙제"}, headers=alice)
    assert res.json()["category"] == "공부"


def test_model_error_does_not_block_saving(monkeypatch):
    def broken(title):
        raise RuntimeError("모델 로딩 실패")
    monkeypatch.setattr(classifier, "predict_category", broken)
    res = client.post("/todos", json={"title": "수학 숙제"}, headers=alice)
    assert res.status_code == 201        # 추천이 실패해도 할 일 저장은 된다
