"""요청 로그 미들웨어.

/health(DB까지 확인)는 공통 시작 저장소의 app/main.py에 이미 있어요.
/health를 여기에 다시 만들지 마세요. 같은 주소가 두 개가 되면 먼저 등록된 쪽만 응답해요.

app/main.py에서 (app = FastAPI(...) 아래):
    from app.monitoring import register_request_logging
    register_request_logging(app)
"""
import logging
import time

from fastapi import FastAPI, Request

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("service")


def register_request_logging(app: FastAPI) -> None:
    @app.middleware("http")
    async def log_requests(request: Request, call_next):
        start = time.perf_counter()
        response = await call_next(request)
        elapsed = (time.perf_counter() - start) * 1000
        logger.info("%s %s %s %.0fms", request.method, request.url.path, response.status_code, elapsed)
        return response
