# main.py — 시작 코드 (회원가입·로그인은 07에서 만든 그대로 들어 있어요)
import jwt
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy.orm import Session

from database import Base, engine, get_db
from models import User, Memo
from security import SECRET_KEY, ALGORITHM, hash_password, verify_password, create_access_token

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Memo API")


# --- ① 회원가입 / 로그인 (07과 같음) ---
class UserCreate(BaseModel):
    username: str = Field(min_length=1, max_length=30)
    password: str = Field(min_length=4)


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


# --- ② 메모 저장하기 (로그인한 사람만) ---
# TODO: MemoCreate(content: 1~200자), MemoOut(id, content, owner_id) 스키마 만들기
# TODO: POST /memos  → 201, 주인은 토큰에서 꺼낸 user.id


# --- ③ 다시 불러오기 (내 것만) ---
# TODO: GET /memos            → 내 메모 목록
# TODO: GET /memos/{memo_id}  → 내 메모 하나, 남의 것이거나 없으면 404


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", reload=True)
