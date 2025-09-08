from fastapi import FastAPI, HTTPException
from database import database, users
import redis.asyncio as redis
import asyncio
import time

app = FastAPI()

# Redis setup using redis.asyncio
redis_client = redis.Redis(host="localhost", port=6379, decode_responses=True)

@app.on_event("startup")
async def startup():
    await database.connect()
    # Test Redis connection
    await redis_client.ping()

@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()
    await redis_client.close()

# Async endpoint with caching
@app.get("/users/{user_id}")
async def get_user(user_id: int):
    # Check Redis cache first
    cached_user = await redis_client.get(f"user:{user_id}")
    if cached_user:
        return {"user_id": user_id, "data": cached_user, "cached": True}

    # DB query
    query = users.select().where(users.c.id == user_id)
    user = await database.fetch_one(query)
    if user:
        # Store in cache for 60 seconds
        await redis_client.set(f"user:{user_id}", str(dict(user)), ex=60)
        return {"user_id": user_id, "data": dict(user), "cached": False}
    else:
        raise HTTPException(status_code=404, detail="User not found")

# Endpoint to test performance
@app.get("/benchmark")
async def benchmark():
    start = time.time()
    tasks = [get_user(i) for i in range(1, 101)]
    await asyncio.gather(*tasks)
    end = time.time()
    return {"time_taken_for_100_requests": end - start}
