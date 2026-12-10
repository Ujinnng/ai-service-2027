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
        try:
            response = await call_next(request)
        except Exception as exc:
            # 처리되지 않은 예외(코드 버그)는 500이 되므로, 한 줄을 남기고 다시 올려 보낸다.
            # (자세한 Traceback은 uvicorn이 따로 출력한다)
            elapsed = (time.perf_counter() - start) * 1000
            logger.error("%s %s 500 %.0fms %s", request.method, request.url.path, elapsed, type(exc).__name__)
            raise
        elapsed = (time.perf_counter() - start) * 1000
        # 5xx는 ERROR로 남겨야 '오류 로그 급증'으로 알아챌 수 있다.
        level = logging.ERROR if response.status_code >= 500 else logging.INFO
        # 경로만 남긴다 (쿼리 문자열·헤더의 토큰·본문의 비밀번호는 남기지 않음).
        logger.log(level, "%s %s %s %.0fms", request.method, request.url.path, response.status_code, elapsed)
        return response
