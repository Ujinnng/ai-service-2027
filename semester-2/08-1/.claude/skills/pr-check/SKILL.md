---
name: pr-check
description: PR을 올리기 전에 테스트, diff 범위, 비밀 정보를 점검할 때 사용
---
1. docker compose run --rm --build app python -m pytest -q 를 실행하고 결과를 보고한다
2. git diff --stat 으로 바뀐 파일 목록을 보여준다
3. .env, 키, 비밀번호가 diff에 있는지 확인한다
4. PR 설명 초안을 '무엇을 / 어떻게 확인했나 / AI를 쓴 부분' 형식으로 쓴다
