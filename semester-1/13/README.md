# 1학기 - 13 · LLM 활용 구조와 프롬프트 설계

## 실습 파일

| 파일 | 설명 |
| --- | --- |
| `llm.py` | LLM 호출을 한 곳에 모은 모듈 (OpenAI SDK, 키·모델 이름은 .env에서) |
| `prompts/subtasks_v1.txt` | SYSTEM_PROMPT 예시 (할 일 쪼개기) |
| `.env.example` | `OPENAI_API_KEY`, `LLM_MODEL` 항목 (값 비움) |
| `tests/test_subtask_suggestions.py` | 가짜 LLM으로 200/502/404 테스트 |

## 노션 페이지에 첨부된 자료 (`attachments/` 폴더)

- todo_app_baseline.zip

노션 수업 페이지: https://app.notion.com/p/43019cb2c53081d0b8e9eed778ef52ad
