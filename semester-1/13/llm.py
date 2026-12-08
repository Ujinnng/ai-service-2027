# llm.py
import os

from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("LLM_API_KEY")


def ask_llm(system: str, user: str) -> str:
    """LLM에게 요청을 보내고 응답 텍스트를 돌려준다."""
    # 수업에서 사용하는 LLM API의 SDK로 이 함수 안만 작성하면 됨
    # (모델 이름, API 키, temperature 등은 여기서만 설정)
    # 예) messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    #     temperature는 낮게(예: 0~0.3) 두면 같은 입력에 비슷한 답을 받을 수 있어요.
    if not API_KEY:
        raise RuntimeError("LLM_API_KEY가 설정되지 않았습니다. .env 파일을 확인하세요.")
    raise NotImplementedError("수업에서 사용하는 LLM SDK 호출 코드를 작성하세요.")
