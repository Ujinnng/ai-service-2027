# 1학기 - 02-3 · HTTP 요청-매개변수 전달방식

## 실습 파일

| 파일 | 설명 |
| --- | --- |
| `ch02/hello_path.py` | 경로 매개변수 예제 (/hi/{who}) |
| `ch02/hello_query.py` | 쿼리 매개변수 예제 (/hi?who=) |
| `ch02/hello_body.py` | 요청 본문 예제 (POST /hi, Body(embed=True)) |
| `ch02/hello_header.py` | HTTP 헤더 예제 (/agent, User-Agent) + who 헤더 변형 (/agent2) |
| `ch02/todos_practice.py` | 실습하기(To-Do 목록 요청) 시작 코드 - todos 리스트 |
| `requirements.txt` | 이 차시 폴더 실행에 필요한 패키지 |

## 실행 방법

노션 페이지는 `hello.py` 한 파일을 예제마다 고쳐 가며 `uvicorn hello:app --reload`로 실행해요.
이 폴더는 예제마다 파일을 나눠 두었으니, 파일 이름에 맞춰 실행하세요.

```bash
cd ch02
uvicorn hello_path:app --reload     # 경로
uvicorn hello_query:app --reload    # 쿼리
uvicorn hello_body:app --reload     # 본문 (python hello_body.py 도 가능)
uvicorn hello_header:app --reload   # 헤더: http -v localhost:8000/agent2 who:Mommy
```

노션 수업 페이지: https://app.notion.com/p/43019cb2c53081168a23dc226cd159d9
