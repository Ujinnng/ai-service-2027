import re

import numpy as np
from rank_bm25 import BM25Okapi
from rag import vector_store


# 한국어는 조사가 붙어 '현장체험학습은' != '현장체험학습'이 되고, 표 안의 '|체육대회|'도 split()으로는 안 나뉘어요.
# 한글·영어·숫자 덩어리를 찾아 두 글자씩(bigram) 잘라 비교해요. 예: '체육대회' -> ['체육', '육대', '대회']
def tokenize(text: str) -> list[str]:
    tokens = []
    for word in re.findall(r"[가-힣A-Za-z0-9]+", text):
        tokens += [word[i:i + 2] for i in range(len(word) - 1)] or [word]
    return tokens


def search(doc_id: str, query: str, n_results: int = 3, alpha: float = 0.5) -> list[str]:

    # BM25는 전체 문서 청크를 대상으로 점수를 계산해야 하므로 ChromaDB에서 모든 청크를 가져옴
    chunks = vector_store.get_all_chunks(doc_id)

    if not chunks:
        return []

    #BM25 검색
    tokenized_corpus = [tokenize(chunk) for chunk in chunks]
    bm25 = BM25Okapi(tokenized_corpus)
    bm25_scores = bm25.get_scores(tokenize(query))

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
