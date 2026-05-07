from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import ChatMessage
from app.utils.dependencies import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    yield db
    db.close()


# SAVE MESSAGE
@router.post("/save-message")
def save_message(
    ride_id: int,
    message: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    new_message = ChatMessage(
        ride_id=ride_id,
        sender_id=current_user.id,
        message=message
    )

    db.add(new_message)

    db.commit()

    return {"message": "saved"}


# GET CHAT HISTORY
@router.get("/chat-history")
def get_chat_history(
    ride_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    messages = db.query(ChatMessage).filter(
        ChatMessage.ride_id == ride_id
    ).all()

    return messages