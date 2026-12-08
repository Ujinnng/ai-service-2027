# 1학기 - 04-2 · Pydantic을 활용한 데이터 유효성 검사

## 실습 파일

| 파일 | 설명 |
| --- | --- |
| `pydantic_test.py` | Pydantic 기본 예제 (User, Product, Event, AdminUser) |
| `creature/model.py` | Pydantic 모델 + FastAPI 예제: 모델 정의 |
| `creature/data.py` | Pydantic 모델 + FastAPI 예제: 가짜 데이터 소스 |
| `creature/web.py` | Pydantic 모델 + FastAPI 예제: GET /creature (uvicorn web:app) |
| `students_query.py` | 실습하기 1 참고: 쿼리 파라미터 필터링 예제 |
| `main.py` | 실습하기 2 대상: 03의 투두 API에 POST /todos + Pydantic 제목 검증(max_length=100) 추가 |
| `tests/test_title_rules.py` | 실습하기 2: 제목 검증 경계값 테스트 |
| `requirements.txt` | 이 차시 폴더 실행에 필요한 패키지 |
| `pytest.ini` | pytest가 폴더 루트의 main.py/database.py를 import할 수 있게 경로 지정 |

노션 수업 페이지: https://app.notion.com/p/43019cb2c5308185a0a1cc0a146e8422
