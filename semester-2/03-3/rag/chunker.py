import tiktoken


def split_text(full_text: str, chunk_size: int = 1000, overlap: int = 200) -> list[str]:
    #문자열 -> 숫자로 변환하기 위한 encoder 가져오기
    #tiktoken.list_encoding_names()

    encoder = tiktoken.encoding_for_model("gpt-4")

    #문자열 -> 숫자로 변환
    total_encoding = encoder.encode(full_text)

    #전체 토큰 개수
    total_token_count = len(total_encoding)

    text_list = []

    #chunk 시작 위치 조절하기
    step = chunk_size - overlap
    for i in range(0, total_token_count, step):
        chunk = total_encoding[i: i + chunk_size]
        #숫자 -> 문자로 변환
        decoded = encoder.decode(chunk)
        #변환한 결과를 text_list에 저장
        text_list.append(decoded)

    #전체 토큰 반환
    return text_list
