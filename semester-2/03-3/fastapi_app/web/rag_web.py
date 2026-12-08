from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from fastapi_app.data.dependency import get_db
from fastapi_app.schema.rag_schema import (
    AskRequest,
    AskResponse,
    DocumentResponse,
    IndexRequest,
    IndexResponse,
)
from fastapi_app.service import rag_service

#router 생성하기
router = APIRouter(prefix="/rag", tags=["RAG"])

#PDF 인덱싱 요청 API
@router.post("/index", response_model=IndexResponse, status_code=status.HTTP_201_CREATED)
def index_document(body: IndexRequest, db: Session = Depends(get_db)):
    try:
        document = rag_service.index_document(body, db)
    except rag_service.DuplicateDocumentError:
        raise HTTPException(status_code=409, detail="이미 사용 중인 doc_id입니다.")
    except rag_service.DocumentReadError:
        raise HTTPException(status_code=400, detail="PDF 파일을 읽을 수 없거나 텍스트가 없습니다.")
    return IndexResponse(doc_id=document.doc_id, chunk_count=document.chunk_count)


#질문 요청 API
@router.post("/ask", response_model=AskResponse)
def ask_document(body: AskRequest, db: Session = Depends(get_db)):
    try:
        answer = rag_service.ask_document(body, db)
    except rag_service.DocumentNotFoundError:
        raise HTTPException(status_code=404, detail="인덱싱된 문서가 없습니다.")
    return AskResponse(answer=answer)

#전체 문서 조회 API
@router.get("/documents", response_model=list[DocumentResponse])
def get_documents(db: Session = Depends(get_db)):
    return rag_service.get_documents(db)
