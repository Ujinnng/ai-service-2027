import pandas as pd
import joblib

from sentence_transformers import SentenceTransformer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.multiclass import OneVsRestClassifier
from sklearn.metrics import accuracy_score, classification_report


df = pd.read_csv("todo_data.csv")

texts = df["content"].tolist()
labels = df["category"].tolist()


X_train_texts, X_test_texts, y_train, y_test = train_test_split(
    texts,
    labels,
    test_size=0.2,
    random_state=42,
    stratify=labels
)


encoder = SentenceTransformer("distiluse-base-multilingual-cased-v2")

X_train = encoder.encode(X_train_texts)
X_test = encoder.encode(X_test_texts)


base_model = LogisticRegression(
    max_iter=1000,
    random_state=42
)

model = OneVsRestClassifier(base_model)


model.fit(X_train, y_train)


y_pred = model.predict(X_test)

lr_acc = accuracy_score(y_test, y_pred)

print("Logistic Regression Accuracy:", lr_acc)
print(classification_report(y_test, y_pred))


sample_text = ["파이썬 알고리즘 문제 풀기"]
sample_vector = encoder.encode(sample_text)

predicted_category = model.predict(sample_vector)[0]
probabilities = model.predict_proba(sample_vector)[0]

print("예측 카테고리:", predicted_category)

for category, probability in zip(model.classes_, probabilities):
    print(f"{category}: {probability:.4f}")


joblib.dump(model, "todo_logistic_regression.joblib")