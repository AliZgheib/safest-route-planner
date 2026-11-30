"""Entry point of the back end. Start it with: uvicorn app.main:app --reload --port 8000"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import health, routes

app = FastAPI(title="Safest Route Planning API")

# The front end runs on port 3000 while developing, so it must be allowed to call us.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api")
app.include_router(routes.router, prefix="/api")
