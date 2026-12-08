# 1학기 - 06 · SQLAlchemy ORM 기초

## 실습 파일

| 파일 | 설명 |
| --- | --- |
| `database.py` | 투두 앱용 SQLAlchemy engine/Base/Session/get_db (테스트의 conftest가 import) |
| `models.py` | Todo ORM 모델 (id, title, done) |
| `main.py` | ORM 기반 투두 API: 목록/추가/하나 조회/완료 표시(PATCH)/삭제, 없으면 404 - 실습 테스트 4개 조건을 만족 |
| `tests/conftest.py` | 테스트 전용 DB(test.db)로 get_db를 바꿔치기 (dependency_overrides) |
| `pytest.ini` | pytest가 폴더 루트의 main.py/database.py를 import할 수 있게 경로 지정 |
| `requirements.txt` | 이 차시 폴더 실행에 필요한 패키지 |
| `school_example/database.py` | 하위 페이지 'SQLAlchemy 핵심 개념 4가지' 예시: engine + Base |
| `school_example/model/__init__.py` | model 패키지 표시 |
| `school_example/model/department.py` | 하위 페이지 예시: Department 모델 |
| `school_example/model/student.py` | 하위 페이지 예시: Student 모델 |
| `school_example/main.py` | 하위 페이지 '올바른 예시': 모델 import 후 create_all (school.db 생성) |

## 노션 페이지에 첨부된 자료 (`attachments/` 폴더)

- orm.py (subpage 'ORM 실습하기' db219cb2c53082079456817c89dccffc)
- ch09.zip (subpage 'FastAPI와 SQLAlchemy ORM 연동하기' ccf19cb2c5308230b58c816bf733643c)

노션 수업 페이지: https://app.notion.com/p/43019cb2c5308179be1be07de109ba72
