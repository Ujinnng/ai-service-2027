import numpy as np
from rank_bm25 import BM25Okapi
from rag import vector_store


def search(doc_id: str, query: str, n_results: int = 3, alpha: float = 0.5) -> list[str]:

    # BM25는 전체 문서 청크를 대상으로 점수를 계산해야 하므로 ChromaDB에서 모든 청크를 가져옴
    chunks = vector_store.get_all_chunks(doc_id)

    if not chunks:
        return []

    #BM25 검색
    tokenized_corpus = [chunk.split() for chunk in chunks]
    bm25 = BM25Okapi(tokenized_corpus)
    bm25_scores = bm25.get_scores(query.split())

    #점수 정규화
    bm25_scores_norm = bm25_scores / (bm25_scores.max() + 1e-9)

    #벡터 거리 계산
    vector_ids, vector_distances = vector_store.query_chunks(doc_id, query, len(chunks))

    vector_scores = np.zeros(len(chunks))
    for idx, dist in zip(vector_ids, vector_distances):
        #점수가 클수록 관련성이 높도록 변환
        vector_scores[int(idx)] = 1 / (1 + dist)
    #0으로 나누는 오류 방지를 위함
    vector_scores_norm = vector_scores / (vector_scores.max() + 1e-9)

    hybrid_scores = alpha * bm25_scores_norm + (1 - alpha) * vector_scores_norm

    """
    - np.argsort()는 점수가 작은 순서의 인덱스를 반환
    - [::-1]로 역순 정렬
    - [:n_results]로 상위 결과만 선택
    """
    top_indices = np.argsort(hybrid_scores)[::-1][:n_results]

    return [chunks[i] for i in top_indices]
