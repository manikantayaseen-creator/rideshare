from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import User
from app.utils.security import hash_password, verify_password, create_token

router = APIRouter()

def get_db():
    db = SessionLocal()
    yield db
    db.close()

# SIGNUP
@router.post("/signup")
def signup(email: str, password: str, db: Session = Depends(get_db)):
    
    # check existing user
    existing = db.query(User).filter(User.email == email).first()
    if existing:
        raise HTTPException(status_code=400, detail="User already exists")

    if len(password) > 72:
        raise HTTPException(
            status_code=400,
            detail="Password too long"
        )
    
    hashed = hash_password(password)

    user = User(
        email=email,
        password=hashed,
        campus_id=1   # later dynamic
    )

    db.add(user)
    db.commit()

    return {"message": "User created successfully"}


# LOGIN
@router.post("/login")
def login(email: str, password: str, db: Session = Depends(get_db)):

    user = db.query(User).filter(User.email == email).first()

    if not user:
        raise HTTPException(status_code=400, detail="User not found")

    if not verify_password(password, user.password):
        raise HTTPException(status_code=400, detail="Wrong password")

    token = create_token({"user_id": user.id})

    return {
        "message": "Login successful",
        "token": token
    }
