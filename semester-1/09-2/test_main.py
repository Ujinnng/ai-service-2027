# test_main.py
import classifier


def test_category_suggestion(monkeypatch, client, alice):
    monkeypatch.setattr(classifier, "predict_category", lambda title: "공부")
    res = client.post("/todos/category-suggestion", json={"title": "수학 숙제"}, headers=alice)
    assert res.json()["category"] == "공부"


def test_model_error_does_not_block_saving(monkeypatch, client, alice):
    def broken(title):
        raise RuntimeError("모델 로딩 실패")
    monkeypatch.setattr(classifier, "predict_category", broken)
    # category를 비워 보내서 POST /todos가 모델을 부르게 해요
    res = client.post("/todos", json={"title": "수학 숙제"}, headers=alice)
    assert res.status_code == 201                  # 모델이 실패해도 할 일 저장은 된다
    assert res.json()["category"] == "미분류"
