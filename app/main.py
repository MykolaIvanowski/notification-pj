from fastapi import FastAPI
import redis
import json
import threading

from config import REDIS_HOST, REDIS_PORT, REDIS_DB, QUEUE_NAME
from worker import worker_loop


redis_db = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB)
app = FastAPI(title="notification service")


@app.on_event("startup")
async def startup_event():
    t = threading.Thread(target=worker_loop, daemon=True)
    t.start()

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/notify/email")
async def notify_email(to: str, subject:str, body:str):
    task = {"type":"email", "to": to, "subject": subject, "body": body}

    redis_db.rpush(QUEUE_NAME, json.dumps(task))
    return {"status": "queued"}