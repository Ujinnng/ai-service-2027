from fastapi import FastAPI, Response, Request, HTTPException
from pydantic import BaseModel
import uuid

app = FastAPI()

# 임시 회원 DB (DB 대체용)
fake_users_db = {
    "testuser": {"password": "password123", "name": "Yu Jin"}
}

# 메모리 세션 저장소 (Redis 적용 전)
session_store = {}

# 로그인 요청 데이터 모델
class LoginRequest(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(response: Response, user: LoginRequest):
    # 1. 유저 검증
    db_user = fake_users_db.get(user.username)
    if not db_user or db_user["password"] != user.password:
        raise HTTPException(status_code=400, detail="아이디나 비밀번호가 틀렸습니다.")
    
    # 2. 세션 ID 생성 (랜덤 UUID)
    session_id = str(uuid.uuid4())
    
    # 3. 딕셔너리에 세션 저장 (Key: 세션ID, Value: 유저명)
    session_store[session_id] = user.username
    
    # 4. 클라이언트에게 쿠키로 세션 ID 발급
    response.set_cookie(key="session_id", value=session_id, httponly=True)
    return {"message": "로그인 성공!"}

@app.get("/me")
def get_my_info(request: Request):
    # 1. 쿠키에서 세션 ID 읽기
    session_id = request.cookies.get("session_id")
    if not session_id:
        raise HTTPException(status_code=401, detail="로그인이 필요합니다.")
    
    # 2. 딕셔너리에서 세션 조회
    username = session_store.get(session_id)
    if not username:
        raise HTTPException(status_code=401, detail="유효하지 않거나 만료된 세션입니다.")
    
    return {"message": f"환영합니다, {username}님!"}

@app.post("/logout")
def logout(response: Response, request: Request):
    session_id = request.cookies.get("session_id")
    
    # 1. 딕셔너리에서 세션 삭제
    if session_id in session_store:
        del session_store[session_id]
        
    # 2. 클라이언트의 쿠키 삭제
    response.delete_cookie("session_id")
    return {"message": "로그아웃 되었습니다."}
