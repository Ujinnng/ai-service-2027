"""2학기 - 02 실습하기: 키워드 검색과 의미 검색 비교하기 (시작 코드)

- QUESTIONS 에 [공통 시작 저장소와 사내 문서 묶음 살펴보기]에서 만든 질문 5개와 정답 문서를 적습니다.
- 청크 크기 200 / 400 / 800 마다 컬렉션을 따로 만들어 같은 질문을 검색합니다.
- 정답 문서가 의미 검색 3위 안에 들어오는 개수를 셉니다.

service-2027 저장소 루트에서 실행하세요.
    python rag/compare_search.py
"""
from pathlib import Path

import chromadb
from chromadb.utils import embedding_functions

DOCS_DIR = Path("docs/company")

# (질문, 정답 문서) — 내가 만든 질문 5개로 바꾸세요.
QUESTIONS = [
    ("신입사원은 노트북을 언제 받나요?", "laptop_policy.md"),
    ("비밀번호는 며칠마다 바꿔야 하나요?", "password_policy.md"),
    # ("질문", "정답 문서.md"),
]

CHUNK_SIZES = [200, 400, 800]


def split_text(text: str, size: int = 400, overlap: int = 50) -> list[str]:
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks


def load_docs() -> dict[str, str]:
    return {p.name: p.read_text(encoding="utf-8") for p in sorted(DOCS_DIR.glob("*.md"))}


def keyword_search(docs: dict[str, str], question: str) -> str | None:
    """파이썬의 in 으로 만든 간단한 키워드 검색: 질문 단어가 가장 많이 들어 있는 문서 1위."""
    words = [w for w in question.replace("?", " ").split() if len(w) >= 2]
    best_name, best_score = None, 0
    for name, text in docs.items():
        score = sum(1 for w in words if w in text)
        if score > best_score:
            best_name, best_score = name, score
    return best_name


def build_collection(client, embed, docs: dict[str, str], size: int):
    name = f"company_docs_{size}"
    try:
        client.delete_collection(name)
    except Exception:
        pass
    collection = client.create_collection(name, embedding_function=embed)
    for doc_name, text in docs.items():
        chunks = split_text(text, size=size, overlap=min(50, size // 4))
        collection.add(
            ids=[f"{doc_name}-{i}" for i in range(len(chunks))],
            documents=chunks,
            metadatas=[{"source": doc_name, "chunk": i} for i in range(len(chunks))],
        )
    return collection


def main():
    docs = load_docs()
    client = chromadb.PersistentClient(path="./chroma")
    embed = embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name="jhgan/ko-sroberta-multitask"
    )

    for size in CHUNK_SIZES:
        collection = build_collection(client, embed, docs, size)
        hits = 0
        print(f"\n===== 청크 크기 {size} =====")
        print("| 질문 | 정답 문서 | 키워드 검색 1위 | 의미 검색 1~3위 | 정답 문서가 3위 안에 있나 |")
        print("| --- | --- | --- | --- | --- |")
        for question, answer in QUESTIONS:
            kw = keyword_search(docs, question)
            res = collection.query(query_texts=[question], n_results=3)
            sources = [m["source"] for m in res["metadatas"][0]]
            ok = answer in sources
            hits += ok
            print(f"| {question} | {answer} | {kw} | {', '.join(sources)} | {'O' if ok else 'X'} |")
        print(f"→ 정답 문서가 3위 안에 들어온 질문: {hits} / {len(QUESTIONS)}")


if __name__ == "__main__":
    main()
