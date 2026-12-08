import jwt
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import User, Todo
from security import (
    SECRET_KEY,
    ALGORITHM,
    hash_password,
    verify_password,
    create_access_token,
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Todo List API")


# --- 요청/응답 스키마 (Pydantic) ---
class UserCreate(BaseModel):
    username: str = Field(min_length=1, max_length=30)
    password: str = Field(min_length=4)


class TodoCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)


class TodoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)   # ORM 객체의 속성을 읽어서 응답으로 변환
    id: int
    title: str
    done: bool
    owner_id: int


# --- 회원가입 / 로그인 ---
@app.post("/signup", status_code=201)
def signup(data: UserCreate, db: Session = Depends(get_db)):
    if db.query(User).filter(User.username == data.username).first():
        raise HTTPException(status_code=409, detail="이미 사용 중인 아이디입니다.")
    user = User(username=data.username, hashed_password=hash_password(data.password))
    db.add(user)
    db.commit()
    return {"username": user.username}


@app.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.username == form.username).first()
    if user is None or not verify_password(form.password, user.hashed_password):
        raise HTTPException(status_code=401, detail="아이디 또는 비밀번호가 올바르지 않습니다.")
    return {"access_token": create_access_token(user.username), "token_type": "bearer"}


# --- 현재 로그인한 사용자 꺼내기 ---
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")   # 토큰이 없으면 자동으로 401


def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)) -> User:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="로그인이 필요합니다.")
    user = db.query(User).filter(User.username == payload.get("sub")).first()
    if user is None:
        raise HTTPException(status_code=401, detail="로그인이 필요합니다.")
    return user


# --- 내 할 일만 보기 ---
@app.get("/todos", response_model=list[TodoOut])
def list_todos(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Todo).filter(Todo.owner_id == user.id).all()


@app.post("/todos", status_code=201, response_model=TodoOut)
def create_todo(data: TodoCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    todo = Todo(title=data.title, owner_id=user.id)   # 주인은 요청 본문이 아니라 토큰에서!
    db.add(todo)
    db.commit()
    db.refresh(todo)   # commit 후 DB에서 id 등을 다시 읽어옴 (없으면 응답이 {}로 올 수 있어요)
    return todo


@app.get("/todos/{todo_id}", response_model=TodoOut)
def get_todo(todo_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id, Todo.owner_id == user.id).first()
    if todo is None:
        raise HTTPException(status_code=404, detail="할 일을 찾을 수 없습니다.")
    return todo


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)
