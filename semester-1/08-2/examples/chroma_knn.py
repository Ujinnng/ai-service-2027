import chromadb
from collections import Counter

client = chromadb.Client()
collection = client.get_or_create_collection(name="task_db")

# 데이터를 파일에 남기려면 PersistentClient를 사용해요.
# 아래 검색은 이 파일에서 데이터를 넣는 collection을 쓰므로, 덮어쓰지 않도록 다른 이름을 써요.
# persistent_client = chromadb.PersistentClient(path="./my_ai_db_tasks")
# persistent_collection = persistent_client.get_or_create_collection(name="db_tasks")

# 코사인 거리를 쓰려면 컬렉션을 만들 때 지정합니다.
# 새 컬렉션이므로 다른 이름으로 받고, add()로 데이터를 다시 넣어야 해요.
# cosine_collection = client.get_or_create_collection(
#     name="task_db_cosine",
#     metadata={"hnsw:space": "cosine"}
# )

collection.add(
    documents=["수학 공부", "영어 공부", "헬스장 가기", "조깅하기", "마트 가기"],
    metadatas=[
        {"category": "공부"}, {"category": "공부"},
        {"category": "운동"}, {"category": "운동"},
        {"category": "쇼핑"}
    ],
    ids=["1", "2", "3", "4", "5"]
)

# 4-2. 의미 기반 검색하기
result = collection.query(
    query_texts=["장보기"],     # 질문
    n_results=3,                # 몇 개를 찾을지 (= KNN의 k)
    include=["documents", "distances"]
)

print(result["documents"])
print(result["distances"])


# 4-3. KNN 연결하기
def classify_text(query, k=3):
    result = collection.query(
        query_texts=[query],
        n_results=k,
        include=["metadatas", "documents"]
    )

    neighbors = result["metadatas"][0]
    docs = result["documents"][0]

    categories = [n["category"] for n in neighbors]
    votes = Counter(categories)
    prediction = votes.most_common(1)[0][0]

    return {"입력": query, "이웃": docs, "투표": dict(votes), "결과": prediction}

print(classify_text("장보기"))
