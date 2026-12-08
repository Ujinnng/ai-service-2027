from transformers import pipeline

pipe = pipeline(
    "zero-shot-classification",
    model="MoritzLaurer/multilingual-MiniLMv2-L6-mnli-xnli"
)

# 미리 정의해야 하는 카테고리
CATEGORIES = ["공부", "운동", "업무", "쇼핑"]


def predict_category(content: str) -> dict:
    result = pipe(content, CATEGORIES)

    top_label = result["labels"][0]
    score_map = dict(zip(result["labels"], result["scores"]))

    return {
        "predicted_category": top_label,
        "score_map": score_map
    }


result = predict_category("신발 사기")
print(result)