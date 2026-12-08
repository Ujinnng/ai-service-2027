import chromadb
import pandas as pd
from sentence_transformers import SentenceTransformer

# Step 1. 임베딩 모델 로드
model = SentenceTransformer("jhgan/ko-sroberta-multitask")

# Step 2. ChromaDB 설정 (코사인 거리)
client = chromadb.Client()
try:
    client.delete_collection(name="todo_classifier")
except Exception:
    pass
collection = client.create_collection(name="todo_classifier", metadata={"hnsw:space": "cosine"})

# Step 3. 데이터 로드 및 벡터 변환
df = pd.read_csv("todo_data.csv")
contents =      # TODO 1. content 컬럼을 리스트로
categories =    # TODO 2. category 컬럼을 리스트로
vectors =       # TODO 3. model.encode()로 벡터 변환
print(f"총 {len(contents)}개의 할 일 데이터를 로드했습니다.")

# Step 4. ChromaDB에 저장
collection.add(
    ids=,           # TODO 4. ID를 문자열 리스트로
    embeddings=,    # TODO 5. 벡터
    documents=,     # TODO 6. 원본 텍스트
    metadatas=,     # TODO 7. [{"category": c}, ...]
)

# Step 5. 자동 분류 함수
def classify_todo(todo_text, k=3):
    query =         # TODO 8. 입력 문장을 벡터로 변환
    results = collection.query(
        query_embeddings=,   # TODO 9.
        n_results=,          # TODO 10.
        include=["documents", "metadatas", "distances"]
    )

    votes = {}
    for neighbor, dist in zip(results["metadatas"][0], results["distances"][0]):
        cat =           # TODO 11. 카테고리 추출
        similarity =    # TODO 12. 코사인 거리 → 유사도 (1 - 거리)
        votes[cat] =    # TODO 13. 카테고리별 점수 누적

    predicted =     # TODO 14. 가장 점수가 높은 카테고리

    return {"predicted": predicted, "document": results["documents"][0], "votes": votes}

# Step 6. 테스트
for todo in ["발표 준비하기", "수영 배우기", "노트 정리하기", "파인다이닝 예약하기"]:
    result = classify_todo(todo)
    print(f"입력: {todo} → 예측: {result['predicted']}")
    print(f"근거 데이터: {result['document']}")
    print(f"투표 점수: { {k: round(v, 2) for k, v in result['votes'].items()} }")
    print("-" * 30)
