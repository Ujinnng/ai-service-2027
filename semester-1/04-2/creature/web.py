from model import Creature        # Creature Pydantic 모델 import
from fastapi import FastAPI       # FastAPI 애플리케이션 클래스 import

# FastAPI 애플리케이션 객체 생성
app = FastAPI()

# GET /creature 요청을 처리하는 엔드포인트
@app.get("/creature")
def get_all() -> list[Creature]:
    # 실제 데이터 접근 함수 import
    from data import get_creatures

    # data.py에 정의된 가짜 데이터 목록 반환
    # 반환되는 값은 Creature 객체 리스트이며,
    # FastAPI가 자동으로 JSON 응답으로 변환함
    return get_creatures()
