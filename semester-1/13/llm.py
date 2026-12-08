# llm.py
# LLM을 부르는 코드는 이 파일에만 둡니다. (OpenAI 공식 Python SDK: pip install openai python-dotenv)
import os
import re

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def ask_llm(system: str, user: str) -> str:
    """LLM에게 요청을 보내고 응답 텍스트를 돌려준다."""
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("LLM_MODEL")     # 모델 이름은 코드에 쓰지 않고 .env에서 읽어요
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY가 설정되지 않았습니다. .env 파일을 확인하세요.")
    if not model:
        raise RuntimeError("LLM_MODEL이 설정되지 않았습니다. 선생님이 알려 준 모델 이름을 .env에 적으세요.")

    client = OpenAI(api_key=api_key, timeout=30)   # 30초 안에 답이 없으면 오류
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    )
    return response.choices[0].message.content or ""


def strip_code_fence(text: str) -> str:
    """LLM이 ```json ... ``` 처럼 코드 펜스로 감싸 답하면 펜스를 벗겨 JSON만 남긴다."""
    text = text.strip()
    match = re.fullmatch(r"```[a-zA-Z]*\s*(.*?)\s*```", text, re.DOTALL)
    return match.group(1) if match else text
