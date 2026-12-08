import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI

#환경 변수 불러오기
load_dotenv()

from fastapi_app.data.db_connect import Base, engine
from fastapi_app.web.rag_web import router as rag_router

#테이블 생성하기 : Base에 등록된 SQLAlchemy 모델을 확인하여 없는 테이블을 생성
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="RAG FastAPI Project",
    description="기존 RAG 코드를 계층형 FastAPI 프로젝트와 연동한 예제",
    version="1.0.0",
)

#라우터 연결하기 : rag/web.py에 정의한 엔드포인트 연결하기
app.include_router(rag_router)


@app.get("/")
def health_check():
    return {"message": "RAG FastAPI server is running."}


if __name__ == "__main__":
    uvicorn.run("fastapi_app.main:app", host="0.0.0.0", port=8001, reload=True)
