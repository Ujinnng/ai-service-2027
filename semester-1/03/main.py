from fastapi import FastAPI, HTTPException

app = FastAPI()

todos = [
    {"id": 1, "title": "study_fastapi", "done": False},
    {"id": 2, "title": "do_homework", "done": True},
    {"id": 3, "title": "clean_room", "done": False},
]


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


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)
