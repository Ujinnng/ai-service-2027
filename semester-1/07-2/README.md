# 1학기 - 07-2 · 작은 기능 끝까지 만들기: 로그인→저장→다시 불러오기, 그리고 AI 답 검증하기

07에서 만든 회원가입·로그인 위에 **메모** 기능 하나를 처음부터 끝까지 만들어요.
1부는 내가 직접, 2부는 AI 답안 A~D에서 틀린 곳을 찾고 테스트로 확인해요.

## 폴더 구성

| 경로 | 설명 |
| --- | --- |
| `requirements.txt` | 필요한 패키지 (07과 같음) |
| `starter/` | **학생 작업 폴더.** 회원가입·로그인은 들어 있고, 메모 API는 `TODO`로 비어 있어요 |
| `starter/models.py` | `User`(07과 같음) + `Memo`(id, content, owner_id) |
| `starter/main.py` | 회원가입·로그인·`get_current_user` + ②③ 단계 `TODO` |
| `starter/tests/conftest.py` | 메모리 DB를 쓰는 테스트 설정 (`client`, `login_as`, `db` 도우미) |
| `starter/tests/test_memos.py` | ① 단계 테스트 예시 + 단계별로 채울 테스트 이름 |
| `ai_answers/answer_a.py` ~ `answer_d.py` | AI가 만든 것처럼 보이는 `main.py` 답안 4개. 각각 틀린 곳이 하나씩 있어요 |
| `tests/test_memos_check.py` | 정답 확인용 테스트 8개 (`conftest.py`의 `--app` 옵션으로 검사할 파일을 골라요) |
| `conftest.py`, `pytest.ini` | 정답 확인용 테스트 설정 |
| `solution_teacher/` | **교사용 참고 답안.** `main.py`, 학생 테스트 답안 `test_memos.py`, 2부 삭제 기능 테스트 예시 `test_delete.py` |

## 실행 방법

```shell
pip install -r requirements.txt
cd starter
uvicorn main:app --reload        # http://127.0.0.1:8000/docs
python -m pytest -q              # 내가 쓴 단계별 테스트
```

## AI 답안 검사하기 (07-2 폴더에서)

```shell
python -m pytest -q                                   # starter/main.py (내 코드) 검사
python -m pytest -q --app ai_answers/answer_a.py      # AI 답안 A 검사
python -m pytest -q --app solution_teacher/main.py    # 교사용 답안 검사 (8 passed)
```

노션 수업 페이지: https://app.notion.com/p/43119cb2c53081db9cbbe77d29d9f2b9

> 노션에 첨부된 학생용 zip에는 교사용 답안 폴더가 들어 있지 않아요. 교사용 답안은 이 GitHub 폴더에서만 볼 수 있어요.
