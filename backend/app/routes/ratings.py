from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Rating
from app.utils.dependencies import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    yield db
    db.close()

@router.post("/rate-user")
def rate_user(
    to_user: int,
    rating: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if rating < 1 or rating > 5:
        raise HTTPException(status_code=400, detail="Rating must be 1-5")

    new_rating = Rating(
        from_user=current_user.id,
        to_user=to_user,
        rating=rating
    )

    db.add(new_rating)
    db.commit()

    return {"message": "Rating submitted"}
