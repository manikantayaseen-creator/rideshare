from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# ── Auth / User ──────────────────────────────────────────────────────────────

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    campus_id: int
    student_id: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    name: str
    email: str
    campus_id: int
    student_id: str
    created_at: datetime

    class Config:
        from_attributes = True


# ── Token ────────────────────────────────────────────────────────────────────

class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    user_id: Optional[int] = None


# ── Ride ─────────────────────────────────────────────────────────────────────

class RideCreate(BaseModel):
    origin: str
    destination: str
    departure_time: datetime
    seats_available: int
    campus_id: int


class RideOut(BaseModel):
    id: int
    origin: str
    destination: str
    departure_time: datetime
    seats_available: int
    campus_id: int
    driver_id: int
    created_at: datetime

    class Config:
        from_attributes = True


# ── Ride Request ──────────────────────────────────────────────────────────────

class RideRequestCreate(BaseModel):
    ride_id: int


class RideRequestOut(BaseModel):
    id: int
    ride_id: int
    requester_id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
