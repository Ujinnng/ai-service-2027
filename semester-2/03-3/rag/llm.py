import os
from google import genai

_client = None


#Gemini 클라이언트 생성
def get_client():
    global _client

    #환경변수가 없으면 즉시 오류 처리
    if _client is None:
        _client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    return _client


def generate(query: str, context: list[str]) -> str:
    prompt = f"""
너는 문서 기반 질의응답 전문가야.
질문(*Question*)에 대한 답을 *Context*에서 찾아서 답해줘.
만약 없다면 지어내지 말고 찾지 못했다고 알려줘.

*Context*:{context}
*Question*: {query}

답변은 한글로 부탁해
"""

    response = get_client().models.generate_content(
        model="gemini-2.5-flash-lite",
        contents=prompt,
    )
    return response.text
