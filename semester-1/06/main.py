from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import Todo

# 모델 파일(models.py)을 import한 뒤에 create_all을 실행해야 todos 테이블이 만들어진다.
Base.metadata.create_all(engine)

app = FastAPI(title="Todo List API (SQLAlchemy)")


class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)


class TodoUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    done: bool | None = None


class TodoResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    done: bool


def find_or_404(db: Session, todo_id: int) -> Todo:
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="할 일을 찾을 수 없습니다.")
    return todo


@app.get("/todos", response_model=list[TodoResponse])
def list_todos(done: bool | None = None, db: Session = Depends(get_db)):
    query = db.query(Todo)
    if done is not None:
        query = query.filter(Todo.done == done)
    return query.all()


@app.post("/todos", status_code=201, response_model=TodoResponse)
def create_todo(data: TodoCreate, db: Session = Depends(get_db)):
    todo = Todo(title=data.title)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return todo


@app.get("/todos/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    return find_or_404(db, todo_id)


@app.patch("/todos/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, data: TodoUpdate, db: Session = Depends(get_db)):
    todo = find_or_404(db, todo_id)
    for key, value in data.model_dump(exclude_unset=True).items():
        setattr(todo, key, value)
    db.commit()
    db.refresh(todo)
    return todo


@app.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = find_or_404(db, todo_id)
    db.delete(todo)
    db.commit()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)
