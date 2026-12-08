import os

import chromadb
from chromadb import Documents, EmbeddingFunction, Embeddings

from rag import embedder as emb

#Chroma 데이터를 저장할 위치 지정, 환경변수 있으면 그 곳으로 / 없으면 ./chroma에 저장
CHROMA_PATH = os.getenv("CHROMA_PATH", "./chroma")


class KoEmbeddingFunction(EmbeddingFunction):
    def __call__(self, input: Documents) -> Embeddings:
        return emb.encode(input)


_client = None


def get_client() -> chromadb.PersistentClient:
    global _client
    if _client is None:
        _client = chromadb.PersistentClient(path=CHROMA_PATH)
    return _client


def get_collection(doc_id: str):
    return get_client().get_or_create_collection(
        name=f"doc_{doc_id}",
        embedding_function=KoEmbeddingFunction()
    )


def add_chunks(doc_id: str, chunks: list[str]):
    collection = get_collection(doc_id)
    ids = [str(i) for i in range(len(chunks))]
    collection.add(documents=chunks, ids=ids)


def query_chunks(doc_id: str, query: str, n_results: int) -> tuple[list[str], list[float]]:
    collection = get_collection(doc_id)
    total = collection.count()

    #저장된 청크가 2개인데, 10개를 요청하면 오류가 발생할 수 있으므로 실제 청크 개수를 넘지 않도록 설정
    n = min(n_results, total)

    result = collection.query(query_texts=query, n_results=n)
    ids = result["ids"][0]
    distances = result["distances"][0]

    """
    반환되는 distances 값은 질문 벡터와 문서 벡터 사이의 거리!
     * 거리가 작다 -> 의미가 비슷하다
     * 거리가 크다 -> 의미가 다르다
    """
    return ids, distances


def delete_collection(doc_id: str):
    get_client().delete_collection(name=f"doc_{doc_id}")


def get_chunk_count(doc_id: str) -> int:
    return get_collection(doc_id).count()


def get_all_chunks(doc_id: str) -> list[str]:
    collection = get_collection(doc_id)
    result = collection.get()
    return result["documents"]
