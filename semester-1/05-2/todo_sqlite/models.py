from pydantic import BaseModel

# 클라이언트가 서버로 보낼 할 일 데이터 (입력용)
class Todo(BaseModel):
    task: str

# 서버가 클라이언트에게 응답할 할 일 데이터 (출력용)
class TodoResponse(BaseModel):
    task_id: int
    task: str
    completed: int  # SQLite 특성상 0(미완료), 1(완료)로 처리
    created_at: str
