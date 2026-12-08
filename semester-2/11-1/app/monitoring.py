"""요청 로그 미들웨어와 /health 헬스체크.

app/main.py에서:
    from app.monitoring import router as health_router, register_request_logging
    register_request_logging(app)
    app.include_router(health_router)
"""
import logging
import time

from fastapi import APIRouter, Depends, FastAPI, HTTPException, Request
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database import get_db  # 저장소의 get_db 위치에 맞게 바꾸세요

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("service")

router = APIRouter()


def register_request_logging(app: FastAPI) -> None:
    @app.middleware("http")
    async def log_requests(request: Request, call_next):
        start = time.perf_counter()
        response = await call_next(request)
        elapsed = (time.perf_counter() - start) * 1000
        logger.info("%s %s %s %.0fms", request.method, request.url.path, response.status_code, elapsed)
        return response


@router.get("/health")
def health(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "ok", "db": "ok"}
    except Exception:
        raise HTTPException(status_code=503, detail={"status": "fail", "db": "fail"})
