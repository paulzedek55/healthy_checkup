
from fastapi import FastAPI
import platform
import time

app = FastAPI(title="Cloud Status API")

start_time = time.time()


@app.get("/")
def home():
    return {
        "message": "Welcome to my Cloud Status API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "cloud-status-api",
        "python_version": platform.python_version(),
        "operating_system": platform.system(),
        "uptime_seconds": round(time.time() - start_time, 2)
    }
