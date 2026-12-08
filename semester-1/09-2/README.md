# 1학기 - 09-2 · AI 기능을 서비스에 안전하게 붙이기: 가짜 모델로 테스트하기

## 실습 파일

| 파일 | 설명 |
| --- | --- |
| `classifier.py` | 모델 호출을 한 곳에 모은 모듈 (predict_category 하나만 노출) |
| `main.py` | 추천(제안) API와 저장 API를 분리한 투두리스트 예제 |
| `conftest.py` | 테스트에서 쓰는 `client`, `alice` fixture |
| `test_main.py` | 가짜 모델(monkeypatch)로 서비스 동작 테스트 |
| `requirements.txt` | 09-2 예제 의존성 |

노션 수업 페이지: https://app.notion.com/p/43019cb2c5308123b482db8914052250
