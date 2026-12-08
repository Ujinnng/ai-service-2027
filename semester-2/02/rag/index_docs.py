"""2학기 - 02 임베딩과 벡터 DB로 사내 문서 검색하기

사내 문서 묶음(docs/company/*.md)을 청크로 나눠 Chroma에 저장하고 의미 검색을 해 봅니다.
service-2027 저장소 루트에서 실행하세요.

    pip install -r requirements-rag.txt
    python rag/index_docs.py
"""
from pathlib import Path

import chromadb
from chromadb.utils import embedding_functions


def split_text(text: str, size: int = 400, overlap: int = 50) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap          # 조금씩 겹치게 나눔
    return chunks


client = chromadb.PersistentClient(path="./chroma")
embed = embedding_functions.SentenceTransformerEmbeddingFunction(
    model_name="jhgan/ko-sroberta-multitask"      # 한국어 문장 임베딩 모델
)
collection = client.get_or_create_collection("company_docs", embedding_function=embed)

for path in Path("docs/company").glob("*.md"):
    chunks = split_text(path.read_text(encoding="utf-8"))
    # 여러 번 실행해도 오류가 나지 않도록 add 대신 upsert 사용
    collection.upsert(
        ids=[f"{path.name}-{i}" for i in range(len(chunks))],
        documents=chunks,
        metadatas=[{"source": path.name, "chunk": i} for i in range(len(chunks))],
    )

results = collection.query(query_texts=["노트북 언제 받아요?"], n_results=3)

for doc, meta, dist in zip(results["documents"][0], results["metadatas"][0], results["distances"][0]):
    print(f"[{meta['source']}] 거리={dist:.3f}")
    print(doc[:80], "...\n")
