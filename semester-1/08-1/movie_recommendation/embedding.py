import numpy as np

class SimpleEmbedding:
    def __init__(self):
        # 실습용 단어 사전: [액션성, 로맨스성, 드라마성, 스릴성]
        self.vocab = {
            '액션': [0.9, 0.1, 0.2, 0.8],
            '로맨스': [0.1, 0.9, 0.3, 0.2],
            '스릴': [0.8, 0.1, 0.7, 0.5],
            '코미디': [0.3, 0.2, 0.1, 0.4],
            '드라마': [0.4, 0.7, 0.5, 0.3],
            '모험': [0.8, 0.3, 0.6, 0.7],
            '판타지': [0.7, 0.4, 0.8, 0.6],
            '스포츠': [0.85, 0.2, 0.5, 0.6],
            '범죄': [0.75, 0.05, 0.8, 0.4],
            '심리': [0.3, 0.6, 0.4, 0.5],
        }

    def embed_text(self, text: str) -> np.ndarray:
        """텍스트를 단어로 나누고, 사전에 있는 단어 벡터의 평균을 구한다."""
        words = text.lower().split()
        vectors = [self.vocab[w] for w in words if w in self.vocab]
        if not vectors:
            return np.zeros(4)
        return np.mean(vectors, axis=0)

    def cosine_similarity(self, vec1: np.ndarray, vec2: np.ndarray) -> float:
        norm_a = np.linalg.norm(vec1)
        norm_b = np.linalg.norm(vec2)
        if norm_a == 0 or norm_b == 0:
            return 0.0
        return float(np.dot(vec1, vec2) / (norm_a * norm_b))


embedder = SimpleEmbedding()
