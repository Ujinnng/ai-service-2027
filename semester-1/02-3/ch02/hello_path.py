from fastapi import FastAPI

app = FastAPI()                     # 전체 웹 애플리케이션을 나타내는 최상위 FastAPI 객체

@app.get("/hi/{who}")               # 경로 데코레이터 : 요청을 아래의 경로 함수에 전달
def greet(who):                     # 경로 함수 : HTTP 요청과 응답의 주요 접점
    return f"Hello? {who}?"
