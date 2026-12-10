# 프로젝트 안내

## 실행 방법
- 서버: docker compose up --build
- 테스트: docker compose run --rm --build app python -m pytest -q

## 규칙
- 수정 전에 바꿀 파일과 이유를 먼저 알려줄 것
- tests/의 기존 기대값은 바꾸지 말 것 (바꿔야 한다면 이유를 먼저 설명)
- 완료 보고에는 실행한 테스트 명령과 실제 결과를 포함할 것
- .env 파일은 읽거나 수정하지 말 것
