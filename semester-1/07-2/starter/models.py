# models.py
from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)   # 같은 아이디 중복 금지
    hashed_password = Column(String, nullable=False)          # 원문이 아니라 해시를 저장

class Memo(Base):
    __tablename__ = "memos"
    id = Column(Integer, primary_key=True)
    content = Column(String, nullable=False)                  # 메모 내용
    owner_id = Column(Integer, ForeignKey("users.id"))        # 이 메모의 주인
