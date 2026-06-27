import logging
import time
from datetime import datetime, timezone

from fastapi import FastAPI, Request


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)

app = FastAPI(title="DevOps Monitoring Lab", version="1.0.0")
START_TIME = time.time()
REQUEST_COUNT = 0


@app.middleware("http")
async def log_requests(request: Request, call_next):
    global REQUEST_COUNT

    started = time.time()
    response = await call_next(request)
    REQUEST_COUNT += 1
    duration_ms = round((time.time() - started) * 1000, 2)

    logging.info(
        "method=%s path=%s status=%s duration_ms=%s",
        request.method,
        request.url.path,
        response.status_code,
        duration_ms,
    )
    return response


@app.get("/")
def root():
    return {"message": "DevOps Monitoring Lab is running"}


@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "devops-monitoring-lab",
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }


@app.get("/metrics")
def metrics():
    return {
        "uptime_seconds": round(time.time() - START_TIME, 2),
        "request_count": REQUEST_COUNT,
    }
