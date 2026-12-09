# 2학기 - 06-2 · 에이전트 전에: 작은 기능 끝까지 만들고 AI 답 검증하기

공통 시작 저장소 **service-2027**(01·02·06 차시 첨부 `service-2027.zip`) 위에 **내 질문 기록** 기능 하나를 Claude Code와 한 단계씩 만들어요.
로그인한 사람이 질문을 저장(POST) → 내 것만 다시 불러오기(GET) → 서버를 껐다 켜도 남아 있기(DB) → 실패하는 경우(401·422·404).

이 폴더는 service-2027에 **얹는(overlay) 파일**이에요. service-2027 폴더 안에 아래처럼 복사해서 써요.

| 이 폴더의 파일 | service-2027 안 어디로 | 누가 |
| --- | --- | --- |
| `tests/test_questions.py` | `tests/test_questions.py` | 학생 (1부 시작할 때. 이 파일은 고치지 않아요) |
| `docs/ai-check-log.md` | `docs/ai-check-log.md` (이미 있으면 그대로 써요) | 학생 |
| `ai_answers/answer_A.py` ~ `answer_D.py` | 하나씩 `app/routers/questions.py`에 덮어쓰기 | 학생 (2부) |
| `solution/app/…` | 같은 경로에 덮어쓰기 | 교사용 참고 답안 |
| `solution/tests/test_questions_delete.py` | `tests/` | 교사용 (2부 다음 기능=삭제의 참고 테스트) |
| `scripts/check_answers.py` | 복사하지 않음 | 교사용 |

## 1부 — AI로 작게 만들고 단계마다 확인 (Claude Code, 4단계)

```bash
# service-2027 폴더에서
cp ../s2-06-2/tests/test_questions.py tests/
git add tests/test_questions.py && git commit -m "test: 내 질문 기록 완료 조건"
python -m pytest tests/test_questions.py -q      # 처음에는 7 failed 가 정상
```

| 단계 | 완료 조건 (테스트) |
| --- | --- |
| ① 로그인한 사용자 | `tests/test_auth.py` (이미 있음) |
| ② 저장하기 | `-k save_question_returns_201` |
| ③ 내 것만 다시 불러오기 | `-k "comes_back or only_mine"` |
| ④ 껐다 켜도 남아 있기 | `-k new_session` + 서버 재시작 확인 |
| ⑤ 실패하는 경우 | `-k "need_login or 422 or 404"` |

단계마다: 커밋(안전 습관 1) → Claude Code에 한 단계만 요청 → `git diff --stat` → 테스트 → ai-check-log 한 줄.
`git diff --stat tests/`는 항상 비어 있어야 해요(안전 습관 4).

## 2부 — AI 답안 A~D에서 틀린 곳 찾기

`ai_answers/answer_*.py`는 같은 기능을 AI가 만든 것처럼 보이는 답안이에요. 각각 그럴듯하지만 틀린 곳이 하나씩 있어요.
1부의 모델(`Question`: `id`, `text`, `owner_id`)이 있는 상태에서 하나씩 `app/routers/questions.py`에 덮어쓰고 테스트를 돌려요.
끝나면 `git restore app/routers/questions.py`로 내 코드로 돌아와요.

## 교사용 확인

```bash
python scripts/check_answers.py <service-2027 폴더>
```

service-2027 원본은 건드리지 않고 임시 폴더에서 참고 답안과 답안 A~D를 차례로 돌려요. (외부 API·키 사용 없음)

노션 수업 페이지: https://app.notion.com/p/43119cb2c53081108598d3fbecbbadeb

> 노션에 첨부된 학생용 zip에는 교사용 답안 폴더가 들어 있지 않아요. 교사용 답안은 이 GitHub 폴더에서만 볼 수 있어요.
