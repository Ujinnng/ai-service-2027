import pymupdf4llm
from sqlalchemy.orm import Session

from fastapi_app.data.document_data import DocumentData
from fastapi_app.schema.rag_schema import AskRequest, IndexRequest
from rag import chunker, hybrid_search, llm, vector_store

#문서를 읽지 못한 경우
class DocumentReadError(Exception):
    pass

#문서를 찾지 못한 경우
class DocumentNotFoundError(Exception):
    pass

#중복문서인 경우
class DuplicateDocumentError(Exception):
    pass


def index_document(body: IndexRequest, db: Session) -> DocumentData:
    """
    중복 문서 여부 확인하기
    -> 같은 doc_id를 다시 저장하면 ChromaDB 청크 ID와 DB 정보가 충돌할 수 있으므로 사전에 막기
    """
    if db.query(DocumentData).filter(DocumentData.doc_id == body.doc_id).first():
        raise DuplicateDocumentError

    #pdf 문서 읽기 : pdf -> markdown (오류가 있다면 예외처리)
    try:
        full_text = pymupdf4llm.to_markdown(body.file_path)
    except Exception as exc:
        raise DocumentReadError from exc

    # 2026_syllabus.pdf처럼 띄어쓰기가 특수 문자로 저장된 PDF는 변환 결과에 '�'(U+FFFD)가 생겨요.
    # 공백으로 되돌려야 BM25가 단어를 나눌 수 있어요.
    full_text = full_text.replace("\ufffd", " ")

    #chunk 분할하기 : 텍스트가 없는 경우 예외 처리
    chunks = chunker.split_text(full_text)
    if not chunks:
        raise DocumentReadError

    #ChromaDB에 저장하기 : 각 청크 임베딩한 뒤 문서별 컬렉션에 저장
    vector_store.add_chunks(body.doc_id, chunks)

    #SQLite에 문서 정보 저장하기
    document = DocumentData(
        doc_id=body.doc_id,
        file_path=body.file_path,
        chunk_count=len(chunks),
    )

    #insert 수행
    db.add(document)

    #commit -> DB에 저장
    db.commit()

    #DB에서 생성된 id, created_at 등의 값을 다시 객체에 반영
    db.refresh(document)
    return document


def ask_document(body: AskRequest, db: Session) -> str:
    # SQLite에 문서 정보가 있고, ChromaDB에도 실제 청크가 있어야 하므로 문서 존재 여부 확인하기
    document = db.query(DocumentData).filter(DocumentData.doc_id == body.doc_id).first()
    if document is None or vector_store.get_chunk_count(body.doc_id) == 0:
        raise DocumentNotFoundError

    # 관련 문서 검색하기 : BM25와 벡터 검색을 결합해 질문과 관련된 청크를 찾기
    context = hybrid_search.search(body.doc_id, body.question)

    #llm 답변 생성(질문 + 검색 문서를 gemini에게 전달해 최종 답변 생성)
    return llm.generate(body.question, context)


#전체 문서 조회
def get_documents(db: Session) -> list[DocumentData]:
    return db.query(DocumentData).order_by(DocumentData.id).all()

#문서 삭제
def delete_document(doc_id: str, db: Session) -> None:
    #삭제할 문서 조회하기
    document = db.query(DocumentData).filter(DocumentData.doc_id == doc_id).first()
    if document is None:
        raise DocumentNotFoundError

    #문서가 존재하면 ChromaDB 삭제하기
    vector_store.delete_collection(doc_id)

    #SQLite의 전체 정보 삭제하기
    db.delete(document)

    #삭제 확정짓기
    db.commit()
