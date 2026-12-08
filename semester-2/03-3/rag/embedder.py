from sentence_transformers import SentenceTransformer

_model = None


#임베딩 모델은 최초 1번만 불러오기
def get_model() -> SentenceTransformer:
    global _model
    if _model is None:
        _model = SentenceTransformer("jhgan/ko-sroberta-multitask")
    return _model


#문장을 임베딩 벡터로 변환하기
def encode(texts: list[str]) -> list[list[float]]:
    model = get_model()

    """
    모델의 결과는 NumPy 배열이므로 일반 Python 리스트로 변환
    -> ChromaDB와 주고받기 쉬운 형태로 만들기 위한 작업
    """
    return model.encode(texts).tolist()
