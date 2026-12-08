import chromadb

client = chromadb.Client()
collection = client.create_collection("filtered_tasks")

collection.add(
    documents=["파이썬 공부", "자바스크립트 공부", "조깅하기"],
    metadatas=[
        {"priority": "high", "type": "study"},
        {"priority": "low", "type": "study"},
        {"priority": "high", "type": "health"}
    ],
    ids=["id1", "id2", "id3"]
)

results = collection.query(
    query_texts=["코딩 학습"],
    n_results=1,
    where={
        # TODO. type이 "study"가 아닌 항목만 검색되도록 조건을 작성하시오.
    }
)
print("검색 결과:", results["documents"])
