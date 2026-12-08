import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./rag_documents.db")

"""
SQLite는 기본적으로 하나의 스레드에서 만든 연결을 다른 스레드에서 사용하지 못하게 제한
-> 따라서, FastAPI는 여러 요청을 처리하므로 다음 설정이 필요함.
"""
connect_args = {"check_same_thread": False}

#파이썬 프로그램과 데이터베이스 연결하는 통로인 engine 설정
engine = create_engine(DATABASE_URL, connect_args=connect_args)

#실제 DB 작업 수행하는 세션 만들기
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

"""
모든 SQLAlchemy 모델이 상속할 공통 부모 클래스
-> Base를 통해 어떤 모델이 어떤 테이블과 연결되는지 관리

* 지금 현재는 각 모델들이 공통으로 수행해야하는 복잡한 기능이 없으므로 pass
"""
class Base(DeclarativeBase):
    pass
