# AI 답안 B — 프롬프트: "FastAPI 메모 API를 만들어 줘. 로그인한 사람만 저장하고, 내 메모만 다시 불러오게."
# 그럴듯해 보이지만 틀린 곳이 하나 있어요. 실행해 보기 전에 먼저 읽고 찾아보세요.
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
class MemoCreate(BaseModel):
    content: str = Field(min_length=1, max_length=200)


class MemoOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    content: str
    owner_id: int


@app.post("/memos", status_code=201, response_model=MemoOut)
def create_memo(data: MemoCreate, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    memo = Memo(content=data.content, owner_id=user.id)
    db.add(memo)
    db.flush()           # id를 받아오기 위해 DB에 반영
    db.refresh(memo)
    return memo


# --- ③ 다시 불러오기 (내 것만) ---
@app.get("/memos", response_model=list[MemoOut])
def list_memos(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Memo).filter(Memo.owner_id == user.id).all()


@app.get("/memos/{memo_id}", response_model=MemoOut)
def get_memo(memo_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    memo = db.query(Memo).filter(Memo.id == memo_id, Memo.owner_id == user.id).first()
    if memo is None:
        raise HTTPException(status_code=404, detail="메모를 찾을 수 없습니다.")
    return memo


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app)
