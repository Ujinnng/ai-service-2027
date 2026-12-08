from fastapi import FastAPI, APIRouter, Depends, Query, HTTPException

app = FastAPI()


# 4️⃣ 라우터 전체에 의존성 주입
async def verify_token(token: str = Query(...)):
    if token != "secure":
        raise HTTPException(status_code=401, detail="Invalid token")

# 이 라우터에 등록한 모든 엔드포인트는 verify_token을 먼저 통과해야 한다.
router = APIRouter(dependencies=[Depends(verify_token)])


@router.get("/public")
async def public_endpoint():
    return {"message": "public endpoint!"}


@router.get("/private")
async def private_endpoint():
    return {"message": "private endpoint!"}


# 라우터의 엔드포인트를 모두 정의한 뒤에 앱에 붙인다.
app.include_router(router)


# 5️⃣ 특정 엔드포인트에만 의존성 주입
async def check_role(role: str = Query(...)):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Invalid role")   # 누구인지는 알지만 권한이 없음 → 403


@app.get("/admin", dependencies=[Depends(check_role)])
async def admin_endpoint():
    return {"message": "admin ok!"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("depends_global:app", reload=True)
