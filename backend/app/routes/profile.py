from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import User
from app.utils.dependencies import get_current_user

router = APIRouter()

def get_db():
    db = SessionLocal()
    yield db
    db.close()


# GET MY PROFILE
@router.get("/profile")
def get_profile(
    current_user: User = Depends(get_current_user)
):

    return current_user


# UPDATE PROFILE
@router.post("/update-profile")
def update_profile(
    name: str,
    gender: str = "",
    bio: str = "",
    profile_picture: str = "",
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    current_user.name = name
    current_user.gender = gender
    current_user.bio = bio
    current_user.profile_picture = profile_picture

    db.commit()

    return {"message": "Profile updated"}