# classifier.py
# 모델을 부르는 코드는 이 파일에만 둡니다.
# 모델을 바꾸고 싶으면(KNN, LR, Hugging Face ...) 이 파일만 고치면 돼요.

CATEGORIES = ["공부", "운동", "업무", "쇼핑"]

_pipe = None


def _get_pipe():
    """처음 호출될 때 한 번만 모델을 불러옵니다. (테스트에서는 호출되지 않음)"""
    global _pipe
    if _pipe is None:
        from transformers import pipeline
        _pipe = pipeline(
            "zero-shot-classification",
            model="MoritzLaurer/multilingual-MiniLMv2-L6-mnli-xnli",
        )
    return _pipe


def predict_category(title: str) -> str:
    """할 일 제목을 받아 가장 알맞은 카테고리 이름 하나를 돌려준다."""
    result = _get_pipe()(title, CATEGORIES)
    return result["labels"][0]
