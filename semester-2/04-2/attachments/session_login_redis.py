from fastapi import FastAPI, Response, Request, HTTPException
from pydantic import BaseModel
import uuid
import redis_practice

app = FastAPI()

# 임시 회원 DB
fake_users_db = {
    "testuser": {"password": "password123", "name": "YuJin"}
}

# Redis 연결 (세션 저장소)
# decode_responses=True를 하면 byte 대신 일반 문자열(String)로 반환됩니다.
redis_client = redis.Redis(host='localhost', port=6379, db=0, decode_responses=True)

class LoginRequest(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(response: Response, user: LoginRequest):
    # 1. 유저 검증
    db_user = fake_users_db.get(user.username)
    if not db_user or db_user["password"] != user.password:
        raise HTTPException(status_code=400, detail="아이디나 비밀번호가 틀렸습니다.")
    
    # 2. 세션 ID 생성
    session_id = str(uuid.uuid4())
    redis_key = f"session:{session_id}" # Redis 키 네이밍 규칙 적용
    
    # 3. Redis에 세션 저장 및 TTL(만료 시간) 설정 (예: 3600초 = 1시간)
    # 앞에서 배운 `SET session:id username EX 3600` 과 완벽히 동일한 동작입니다.
    redis_client.set(redis_key, user.username, ex=3600)
    
    # 4. 클라이언트에게 쿠키 발급
    response.set_cookie(key="session_id", value=session_id, httponly=True)
    return {"message": "로그인 성공!"}

@app.get("/me")
def get_my_info(request: Request):
    session_id = request.cookies.get("session_id")
    if not session_id:
        raise HTTPException(status_code=401, detail="로그인이 필요합니다.")
    
    redis_key = f"session:{session_id}"
    
    # 1. Redis에서 세션 조회 (앞서 배운 `GET` 명령어)
    username = redis_client.get(redis_key)
    
    if not username:
        raise HTTPException(status_code=401, detail="유효하지 않거나 만료된 세션입니다.")
    
    # (선택) 유저가 활동했으므로 TTL(만료시간)을 다시 1시간으로 연장 (`EXPIRE` 명령어)
    redis_client.expire(redis_key, 3600)
    
    return {"message": f"환영합니다, {username}님!"}

@app.post("/logout")
def logout(response: Response, request: Request):
    session_id = request.cookies.get("session_id")
    
    if session_id:
        redis_key = f"session:{session_id}"
        # 1. Redis에서 세션 삭제 (앞서 배운 `DEL` 명령어)
        redis_client.delete(redis_key)
        
    # 2. 클라이언트 쿠키 삭제
    response.delete_cookie("session_id")
    return {"message": "로그아웃 되었습니다."}
