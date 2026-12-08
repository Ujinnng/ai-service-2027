# 2학기 - 03-3 · RAG + FastAPI 연동하기

## 실습 파일

| 파일 | 설명 |
| --- | --- |
| `.env.example` | GEMINI_API_KEY, CHROMA_PATH, DATABASE_URL |
| `requirements.txt` | 프로젝트 의존성 |
| `rag/__init__.py` | 패키지 표시 |
| `rag/chunker.py` | tiktoken 기반 토큰 청크 분할 |
| `rag/embedder.py` | ko-sroberta 임베딩 모델 1회 로딩 |
| `rag/vector_store.py` | 문서별 Chroma 컬렉션 저장/검색/삭제 |
| `rag/hybrid_search.py` | BM25 + 벡터 하이브리드 검색 |
| `rag/llm.py` | Gemini 답변 생성 |
| `fastapi_app/__init__.py` | 패키지 표시 |
| `fastapi_app/data/__init__.py` | 패키지 표시 |
| `fastapi_app/data/db_connect.py` | SQLAlchemy engine/Session/Base |
| `fastapi_app/data/document_data.py` | documents 테이블 모델 |
| `fastapi_app/data/dependency.py` | get_db 의존성 |
| `fastapi_app/schema/__init__.py` | 패키지 표시 |
| `fastapi_app/schema/rag_schema.py` | 요청/응답 스키마 |
| `fastapi_app/service/__init__.py` | 패키지 표시 |
| `fastapi_app/service/rag_service.py` | 인덱싱/질문/조회/삭제 서비스 계층 |
| `fastapi_app/web/__init__.py` | 패키지 표시 |
| `fastapi_app/web/rag_web.py` | /rag/index, /rag/ask, /rag/documents 라우터 |
| `fastapi_app/main.py` | FastAPI 앱 진입점 (port 8001) |

## 노션 페이지에 첨부된 자료 (`attachments/` 폴더)

- rag_fastapi_project.zip

노션 수업 페이지: https://app.notion.com/p/43019cb2c5308103b8c6f1121fd34180
