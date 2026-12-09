from contextlib import asynccontextmanager
from fastapi import FastAPI
from typing import List
import service
from models import Todo, TodoResponse
from database import init_db

# 서버가 시작될 때 데이터베이스 테이블을 확인하고 생성합니다.
# (예전의 @app.on_event("startup")은 deprecated라서 lifespan을 써요)
@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()      # yield 앞: 서버가 켜질 때 한 번 실행
    yield          # yield 뒤: 서버가 꺼질 때 실행 (여기선 할 일 없음)

app = FastAPI(title="Todo List API", lifespan=lifespan)

# [GET] 할 일 전체 조회
@app.get("/todos", response_model=List[TodoResponse])
def get_todos():
    return service.find_all()

# [POST] 할 일 추가
@app.post("/todos")
def create_todo(todo: Todo):
    service.insert_one(todo)
    return {"message": "할 일이 성공적으로 추가되었습니다."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)
