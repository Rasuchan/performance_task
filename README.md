FastAPI Performance Optimization Demo
Overview

This project demonstrates a FastAPI API optimized for performance. It covers:

Database query optimization using async queries and connection pooling

Caching with Redis to reduce DB hits

Async processing for handling multiple requests efficiently

Performance benchmarking to measure improvements

The project provides a minimal setup to quickly test and understand performance optimizations.

Tech Stack

FastAPI – API framework

PostgreSQL – Database

Redis – Caching

databases + asyncpg – Async DB access & connection pooling

redis.asyncio – Async Redis client

uvicorn – ASGI server

Project Structure
fastapi_perf_demo/
│
├─ main.py          # FastAPI app with caching & benchmarking
├─ database.py      # DB connection, models, pooling
├─ models.py        # SQLAlchemy models
├─ requirements.txt # Dependencies
└─ README.md

Setup Instructions
1. Clone the repo
git clone <repo-url>
cd fastapi_perf_demo

2. Install dependencies
pip install -r requirements.txt

3. Start PostgreSQL & Redis

Ensure PostgreSQL has a database testdb and user postgres with password password.

Ensure Redis is running locally on port 6379.

Tip: Make sure the PostgreSQL user has privileges to create tables in the public schema.

4. Run the app
uvicorn main:app --reload

API Endpoints
1. Get User
GET /users/{user_id}


First request → fetched from database (cached: False)

Subsequent requests → fetched from Redis cache (cached: True)

Example Response:

{
  "user_id": 1,
  "data": {"id":1, "name":"Alice", "email":"alice@example.com"},
  "cached": false
}

2. Benchmark Performance
GET /benchmark


Measures time taken to fetch 100 users asynchronously.

Example Response:

{
  "time_taken_for_100_requests": 0.5234
}

Features Implemented
Requirement	Implementation
Database query optimization	Async queries using databases + connection pooling
Caching strategies	Redis caching with 60-second TTL
Connection pooling	Managed by asyncpg + databases
Async processing	Async endpoints + asyncio.gather for concurrent requests
Performance benchmarking	/benchmark endpoint to measure 100 async requests
Async/await patterns	Entire API uses async/await for efficiency


How to Test

Fetch a user:
GET http://127.0.0.1:8000/users/1

First request → from DB

Second request → from Redis cache

Run benchmark:
GET http://127.0.0.1:8000/benchmark

Measures async performance for 100 users
