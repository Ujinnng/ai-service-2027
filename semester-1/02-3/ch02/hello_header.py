from fastapi import FastAPI, Header

app = FastAPI()

@app.get("/agent")
def get_agent(user_agent: str = Header()):
    return user_agent

# 헤더 값과 함께 요청하는 변형: http -v localhost:8000/agent2 who:Mommy
@app.get("/agent2")
def get_agent2(who: str = Header()):
    return f"hello, {who}"

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("hello_header:app", reload=True)
