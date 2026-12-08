# tests/conftest.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database import Base, get_db
from main import app

test_engine = create_engine("sqlite:///./test.db", connect_args={"check_same_thread": False})
TestSession = sessionmaker(bind=test_engine)

def override_get_db():
    db = TestSession()
    try:
        yield db
    finally:
        db.close()

Base.metadata.drop_all(bind=test_engine)     # 테스트마다 빈 DB에서 시작
Base.metadata.create_all(bind=test_engine)
app.dependency_overrides[get_db] = override_get_db
