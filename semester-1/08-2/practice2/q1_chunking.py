text = "인공지능은 컴퓨터 과학의 한 분야입니다. 최근 LLM의 발전으로 RAG 시스템이 주목받고 있습니다. 벡터 DB는 이러한 시스템의 핵심입니다."

def chunk_text(text, chunk_size=20, overlap=5):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start = end - overlap
    return chunks

def chunk_text_by_period(text):
    # TODO 1. 마침표(.)를 기준으로 문장을 분리하시오.
    # TODO 2. 앞뒤 공백을 제거하시오.
    # TODO 3. 빈 문자열은 제외하시오.
    # TODO 4. 각 문장 끝에 마침표를 다시 붙이시오.
    chunks = []
    return chunks

for i, chunk in enumerate(chunk_text_by_period(text)):
    print(f"Chunk {i+1}: {chunk}")
