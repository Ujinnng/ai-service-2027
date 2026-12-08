from fastapi import FastAPI, Depends, Query, HTTPException


# 4️⃣ 전체 라우터 수준에서 의존성 주입
async def verify_token(token: str = Query(...)):
    if token != "secure":
        raise HTTPException(status_code=401, detail="Invalid token")

app_dep = FastAPI(dependencies=[Depends(verify_token)])


@app_dep.get("/public")
async def public_endpoint():
    return {"message": "public endpoint!"}


@app_dep.get("/private")
async def private_endpoint():
    return {"message": "private endpoint!"}


# 5️⃣ 특정 라우터 하위에 의존성 주입
async def check_role(role: str = Query(...)):
    if role != "admin":
        raise HTTPException(status_code=401, detail="Invalid role")


@app_dep.get("/admin", dependencies=[Depends(check_role)])
async def admin_endpoint():
    return {"message": "admin ok!"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("depends_global:app_dep", reload=True)
