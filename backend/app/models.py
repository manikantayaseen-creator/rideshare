from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.sql import func
from app.database import Base
from datetime import datetime
from sqlalchemy import DateTime

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)

    ride_id = Column(Integer)

    sender_id = Column(Integer)

    message = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)
    
class User(Base):
    __tablename__ = "users"

    id         = Column(Integer, primary_key=True, index=True)
    name       = Column(String, nullable=True)
    email      = Column(String, unique=True, index=True, nullable=False)
    password   = Column(String, nullable=False)
    campus_id  = Column(Integer, nullable=False)
    student_id = Column(String, unique=True, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Ride(Base):
    __tablename__ = "rides"

    id = Column(Integer, primary_key=True)
    source = Column(String)
    destination = Column(String)
    time = Column(String)
    ride_datetime = Column(DateTime, default=datetime.utcnow)

    seats = Column(Integer)

    vehicle_type = Column(String)        # bike / car / auto
    gender_preference = Column(String)   # male / female / any
    cost = Column(Integer)               # price per seat
    is_name_visible = Column(Boolean, default=True)

    status = Column(String, default="active")  # active / completed

    creator_id = Column(Integer, ForeignKey("users.id"))
    campus_id = Column(Integer)

class RideRequest(Base):
    __tablename__ = "ride_requests"

    id = Column(Integer, primary_key=True)

    ride_id = Column(Integer, ForeignKey("rides.id"))
    user_id = Column(Integer, ForeignKey("users.id"))

    status = Column(String, default="pending")  # pending / accepted / rejected

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True)
    ride_id = Column(Integer)
    sender_id = Column(Integer)
    message = Column(String)

class Rating(Base):
    __tablename__ = "ratings"

    id = Column(Integer, primary_key=True)
    from_user = Column(Integer)
    to_user = Column(Integer)
    rating = Column(Integer)  # 1–5

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)

    ride_id = Column(Integer)

    sender_id = Column(Integer)

    message = Column(String)

    created_at = Column(DateTime, default=datetime.utcnow)