# 1학기 - 07 · 회원가입·로그인과 '내 할 일만 보기'

## 실습 파일

| 파일 | 설명 |
| --- | --- |
| `requirements.txt` | 07 단원까지 필요한 패키지 |
| `database.py` | SQLAlchemy engine/Base/Session/get_db (06과 동일) |
| `models.py` | User 모델 + Todo에 owner_id 연결 |
| `security.py` | 비밀번호 해시와 JWT 토큰 생성 (SECRET_KEY는 환경변수/.env에서 읽음) |
| `.env.example` | `.env`로 복사해 SECRET_KEY를 넣는 예시 파일 |
| `main.py` | 회원가입/로그인/get_current_user/내 할 일만 보기(목록·추가·조회) API. 수정·삭제 API는 📜 실습하기에서 직접 추가 |
| `tests/conftest.py` | 테스트 전용 DB(test.db) override - 06에서 가져옴 |
| `tests/test_auth.py` | 권한 테스트 (로그인 없으면 401, 남의 할 일 404) |
| `pytest.ini` | pytest가 폴더 루트의 main.py/database.py를 import할 수 있게 경로 지정 |

노션 수업 페이지: https://app.notion.com/p/43019cb2c53081fda769f11283604c98
