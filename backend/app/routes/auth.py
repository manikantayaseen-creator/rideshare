from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import User
from app.utils.security import hash_password, verify_password, create_token
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer




router = APIRouter()

def get_db():
    db = SessionLocal()
    yield db
    db.close()

# SIGNUP
@router.post("/signup")
def signup(
    name: str,
    email: str,
    password: str,
    gender: str,
    student_id: str,
    campus_id: int,
    db: Session = Depends(get_db)
):
    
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
    name=name,
    email=email,
    password=hashed,
    gender=gender,
    student_id=student_id,
    campus_id=campus_id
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
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from fastapi import Depends, HTTPException
from app.models import User

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

SECRET_KEY = "secretkey"
ALGORITHM = "HS256"

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):

    credentials_exception = HTTPException(
        status_code=401,
        detail="Could not validate credentials"
    )

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("user_id")

        if user_id is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = db.query(User).filter(
        User.id == user_id
    ).first()

    if user is None:
        raise credentials_exception

    return user