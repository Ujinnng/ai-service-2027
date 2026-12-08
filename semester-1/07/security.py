# security.py
import os
from datetime import datetime, timedelta, timezone
import jwt
from dotenv import load_dotenv
from pwdlib import PasswordHash

load_dotenv()   # 프로젝트 폴더의 .env 파일을 읽어 환경변수로 등록

# 비밀키는 코드에 직접 쓰지 않고 환경변수(.env)에서 읽어요. .env는 GitHub에 올리지 않아요.
# 두 번째 값은 .env가 없을 때만 쓰는 수업용 기본값이에요. 실제 서비스에서는 절대 쓰지 마세요!
SECRET_KEY = os.getenv("SECRET_KEY", "dev-only-insecure-key-change-me-in-env-file")
ALGORITHM = "HS256"
password_hash = PasswordHash.recommended()

def hash_password(plain: str) -> str:
    return password_hash.hash(plain)

def verify_password(plain: str, hashed: str) -> bool:
    return password_hash.verify(plain, hashed)

def create_access_token(username: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    return jwt.encode({"sub": username, "exp": expire}, SECRET_KEY, algorithm=ALGORITHM)
