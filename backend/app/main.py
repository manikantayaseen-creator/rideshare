from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import profile

from app.database import Base, engine
from app.routes import auth, rides, requests, ratings
from app.routes import chat

# Create all tables on startup
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Student RideShare API",
    description="Campus-separated ride sharing for students only",
    version="1.0.0",
)

# CORS – allow React dev server during development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(rides.router)
app.include_router(requests.router)
app.include_router(ratings.router)
app.include_router(chat.router)
app.include_router(profile.router)


@app.get("/", tags=["Health"])
def home():
    return {"message": "Student RideShare backend is running 🚀"}

import threading
import time
from app.utils.scheduler import expire_rides

def run_scheduler():
    while True:
        expire_rides()
        time.sleep(300)  # every 5 minutes

threading.Thread(target=run_scheduler, daemon=True).start()

