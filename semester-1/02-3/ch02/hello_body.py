from fastapi import FastAPI, Body

app = FastAPI()

@app.post("/hi")
def greet(who:str = Body(embed=True)):       #Body(embed=True)로 JSON 형식의 요청 본문에서 who 값을 가져옴을 명시
    return f"Hello? {who}?"

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("hello_body:app", reload=True)
