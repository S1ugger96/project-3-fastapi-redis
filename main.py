from fastapi import FastAPI
import redis
import os
import psycopg2

app = FastAPI()

r = redis.Redis(host=os.environ['REDIS_HOST'], port=6379, decode_responses=True)

def get_db():
    return psycopg2.connect(
        host=os.environ['DB_HOST'],
        database=os.environ['DB_NAME'],
        user=os.environ['DB_USER'],
        password=os.environ['DB_PASSWORD']
    )

@app.get('/')
def root():
    visits = r.incr('visits')
    return {
        "message": "FastAPI + PostgreSQL + Redis!",
        "visits": visits
    }

@app.get('/health')
def health():
    return {"status": "ok"}
