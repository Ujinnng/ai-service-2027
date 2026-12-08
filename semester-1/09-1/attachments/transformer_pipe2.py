from transformers import pipeline


pipe = pipeline(
    "zero-shot-classification",
    model="MoritzLaurer/multilingual-MiniLMv2-L6-mnli-xnli"
)


CATEGORIES = ["공부", "운동", "업무", "쇼핑"]


def predict_category(content: str) -> dict:
    result = pipe(content, CATEGORIES)

    top_label = result["labels"][0]
    top_score = result["scores"][0]

    score_map = dict(zip(result["labels"], result["scores"]))

    return {
        "predicted_category": top_label,
        "confidence": top_score,
        "score_map": score_map
    }


if __name__ == "__main__":
    test_texts = [
        "신발 사기",
        "파이썬 알고리즘 문제 풀기",
        "헬스장 가서 하체 운동하기",
        "팀 프로젝트 회의 자료 정리하기"
    ]

    for text in test_texts:
        result = predict_category(text)

        print("입력:", text)
        print("예측:", result["predicted_category"])
        print("신뢰도:", result["confidence"])
        print("전체 점수:", result["score_map"])
        print("-" * 40)