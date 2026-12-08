import pandas as pd
import joblib

from sentence_transformers import SentenceTransformer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


# 1. 데이터 불러오기
df = pd.read_csv("todo_data.csv")

texts = df["content"].tolist()
labels = df["category"].tolist()


# 2. 학습 데이터와 테스트 데이터 분리
X_train_texts, X_test_texts, y_train, y_test = train_test_split(
    texts,
    labels,
    test_size=0.2,
    random_state=42,
    stratify=labels
)


# 3. 문장을 임베딩 벡터로 변환
encoder = SentenceTransformer("distiluse-base-multilingual-cased-v2")

X_train = encoder.encode(X_train_texts)
X_test = encoder.encode(X_test_texts)


# 4. Random Forest 모델 생성
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)


# 5. 모델 학습
model.fit(X_train, y_train)


# 6. 예측
y_pred = model.predict(X_test)


# 7. 정확도 평가
rf_acc = accuracy_score(y_test, y_pred)

print("Random Forest Accuracy:", rf_acc)
print(classification_report(y_test, y_pred, zero_division=0))


# 8. 예측 확률 확인
sample_text = ["파이썬 알고리즘 문제 풀기"]
sample_vector = encoder.encode(sample_text)

predicted_category = model.predict(sample_vector)[0]
probabilities = model.predict_proba(sample_vector)[0]

print("예측 카테고리:", predicted_category)

for category, probability in zip(model.classes_, probabilities):
    print(f"{category}: {probability:.4f}")


# 9. 특징 중요도 확인
importances = model.feature_importances_

top_indices = importances.argsort()[-10:][::-1]

print("상위 중요 임베딩 차원 10개")

for idx in top_indices:
    print(f"embedding dimension {idx}: {importances[idx]:.6f}")


# 10. 모델 저장
joblib.dump(model, "todo_random_forest.joblib")