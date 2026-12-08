# 프로젝트 기획서

## 서비스 이름과 한 줄 소개
예) 북노트 — 읽은 책을 기록하면 비슷한 책을 추천해주는 서비스

## 누가, 왜 쓰나요?
사용자:
해결하는 문제:

## 데이터 (테이블)
| 테이블 | 주요 컬럼 | 관계 |
| --- | --- | --- |
| users | id, email, hashed_password | |
| books | id, title, review, owner_id | users 1:N books |

## 엔드포인트 목록
| 메서드 | 경로 | 설명 | 로그인 필요 |
| --- | --- | --- | --- |
| POST | /auth/signup | 회원가입 | X |
| POST | /auth/login | 로그인 | X |
| POST | /books | 책 기록 추가 | O |
| GET | /books | 내 책 목록 | O |
| PATCH | /books/{id} | 기록 수정 | O |
| DELETE | /books/{id} | 기록 삭제 | O |
| GET | /books/{id}/similar | 비슷한 책 추천 (AI) | O |

## AI 기능
- 사용하는 방식:
- 입력과 출력:
- 실패하거나 결과가 이상할 때:

## 필수 요건 체크
- [ ] R1 ~ R18
