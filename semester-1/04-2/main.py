from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

todos = [
    {"id": 1, "title": "study_fastapi", "done": False},
    {"id": 2, "title": "do_homework", "done": True},
    {"id": 3, "title": "clean_room", "done": False},
]


class TodoCreate(BaseModel):
    # 실습하기 2 3️⃣: max_length=100 을 101로 바꿔 보고 어떤 테스트가 실패하는지 확인
    title: str = Field(min_length=1, max_length=100)


@app.get("/todos")
def list_todos(done: bool | None = None):
    if done is None:
        return todos
    return [t for t in todos if t["done"] == done]


@app.get("/todos/{todo_id}")
def get_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="할 일을 찾을 수 없습니다.")


@app.post("/todos", status_code=201)
def create_todo(data: TodoCreate):
    new_id = max((t["id"] for t in todos), default=0) + 1
    todo = {"id": new_id, "title": data.title, "done": False}
    todos.append(todo)
    return todo


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)
