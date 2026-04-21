import json
import redis
from config import REDIS_HOST, REDIS_PORT, REDIS_DB, QUEUE_NAME
from email_sender import send_email

redis_db = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB)

def process_notification(task: dict):
    if task["type"] == "email":
        send_email(to=task["to"], subject=task["subject"], body=task["body"])
    else:
        print(f"[NOTIFICATION] unknown task type: {task['type']}")


def worker_loop():
    print("[WORKER] start")

    while True:
        _, data= redis_db.blop(QUEUE_NAME)
        task = json.loads(data)
        process_notification(task)





