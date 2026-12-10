# 2학기 - 08-1 · 하네스 엔지니어링: CLAUDE.md·권한·Hooks·Skills·MCP

## 실습 파일

| 파일 | 설명 |
| --- | --- |
| `CLAUDE.md` | 프로젝트 규칙·실행 방법 예시 |
| `.claude/settings.json` | 팀 공용 권한 설정(.env·.env.* 읽기 금지) + Stop Hook 등록 |
| `.claude/hooks/run-tests.sh` | Stop Hook 스크립트: 멈추기 전 `--build`로 이미지를 다시 만들어 현재 코드로 테스트 실행, 실패 시 exit 2로 Claude에게 전달 (`stop_hook_active`면 바로 종료해 무한 반복 방지) |
| `.claude/skills/pr-check/SKILL.md` | PR 전 점검 절차 Skill 예시 |
| `docs/ai-check-log.md` | 실습 제출물: 에이전트가 틀린 점 기록 (section 7 하네스 키우기 ②) |
| `docs/harness-comparison.md` | 실습 제출물: 하네스 없이/추가 후 비교표 |

노션 수업 페이지: https://app.notion.com/p/43019cb2c53081a68fb4f6b4baad9f42
