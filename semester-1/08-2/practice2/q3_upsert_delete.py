import chromadb

client = chromadb.Client()
collection = client.get_or_create_collection("crud_demo")

collection.add(documents=["사과 사기"], metadatas=[{"status": "todo"}], ids=["task_1"])
collection.upsert(documents=["사과 3개 사기"], metadatas=[{"status": "done"}], ids=["task_1"])
print("Upsert 후:", collection.get(ids=["task_1"]))

# TODO. status가 "done"인 데이터를 모두 삭제하시오.
collection.delete(
    where={
        # 조건 작성
    }
)
print("Delete 후 문서 개수:", collection.count())
