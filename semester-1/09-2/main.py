# main.py
from fastapi import Depends, FastAPI, Header, HTTPException
from pydantic import BaseModel, Field

import classifier  # ⚠ from classifier import predict_category 로 가져오면 monkeypatch가 적용되지 않아요!

app = FastAPI(title="투두리스트 - 카테고리 추천")

# 수업용 간단한 로그인: 토큰 → 사용자 이름
TOKENS = {"alice-token": "alice", "bob-token": "bob"}
TODOS: list[dict] = []


def get_current_user(authorization: str = Header(default="")) -> str:
    token = authorization.removeprefix("Bearer ").strip()
    user = TOKENS.get(token)
    if user is None:
        raise HTTPException(status_code=401, detail="로그인이 필요합니다.")
    return user


class SuggestionRequest(BaseModel):
    title: str = Field(min_length=1)


class TodoCreate(BaseModel):
    title: str = Field(min_length=1)
    category: str | None = None   # 사용자가 확정한 카테고리 (없으면 "미분류")


@app.post("/todos/category-suggestion")
def suggest_category(req: SuggestionRequest, user: str = Depends(get_current_user)):
    """모델이 카테고리를 '제안'만 합니다. 저장하지 않아요."""
    try:
        category = classifier.predict_category(req.title)
    except Exception:
        # 모델이 실패해도 서비스는 멈추지 않는다
        return {"category": None, "detail": "추천을 만들지 못했습니다. 직접 선택해 주세요."}
    return {"category": category}


@app.post("/todos", status_code=201)
def create_todo(todo: TodoCreate, user: str = Depends(get_current_user)):
    """사용자가 확정한 카테고리로 저장합니다. 모델을 부르지 않으므로 모델이 고장 나도 저장은 됩니다."""
    item = {
        "id": len(TODOS) + 1,
        "owner": user,
        "title": todo.title,
        "category": todo.category or "미분류",
    }
    TODOS.append(item)
    return item


@app.get("/todos")
def list_todos(user: str = Depends(get_current_user)):
    return [t for t in TODOS if t["owner"] == user]
