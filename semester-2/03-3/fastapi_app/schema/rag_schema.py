from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

"""
PDF 인덱싱 요청 -> pdf 전달, chunking 요청
{
  "doc_id":"syllabus2026",
  "file_path":"./2026_syllabus.pdf"
}
"""
class IndexRequest(BaseModel):
    doc_id: str = Field(min_length=1, max_length=100)
    file_path: str = Field(min_length=1)

"""
PDF 인덱싱 응답 -> chunking 결과 응답
{
  "doc_id":"syllabus2026",
  "chunk_count":27
}
"""
class IndexResponse(BaseModel):
    doc_id: str
    chunk_count: int

#질문 요청과 응답
class AskRequest(BaseModel):
    doc_id: str = Field(min_length=1, max_length=100)
    question: str = Field(min_length=1)

class AskResponse(BaseModel):
    answer: str

#문서 조회 응답
#from_attributes = True : SQLAlchemy 모델 객체를 Pydantic 응답 객체로 변환할 수 있게 함.
#DocumentData 객체 -> DocumentResponse -> JSON 응답 의 과정으로 동작함.
class DocumentResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    doc_id: str
    file_path: str
    chunk_count: int
    created_at: datetime
