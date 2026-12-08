from datetime import datetime

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from fastapi_app.data.db_connect import Base


class DocumentData(Base):
    __tablename__ = "documents"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    # 하나의 doc_id가 하나의 문서만 나타내도록 중복을 제한
    # 또한 doc_id를 조회 조건으로 자주 사용하므로 검색용 인덱스를 생성
    doc_id: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    file_path: Mapped[str] = mapped_column(String(500))
    chunk_count: Mapped[int] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
