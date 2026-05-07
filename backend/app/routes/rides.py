from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import Ride, User
from app.utils.dependencies import get_current_user

router = APIRouter(prefix="/rides", tags=["Rides"])

def get_db():
    db = SessionLocal()
    yield db
    db.close()

@router.post("/create-ride")
def create_ride(
    source: str,
    destination: str,
    time: str,
    seats: int,
    vehicle_type: str,
    gender_preference: str,
    cost: int,
    is_name_visible: bool,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    ride = Ride(
        source=source,
        destination=destination,
        time=time,
        seats=seats,
        vehicle_type=vehicle_type,
        gender_preference=gender_preference,
        cost=cost,
        is_name_visible=is_name_visible,
        creator_id=current_user.id,
        campus_id=current_user.campus_id
    )

    db.add(ride)
    db.commit()

    return {"message": "Ride created"}

@router.get("/")
def get_rides(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    rides = db.query(Ride).filter(
        Ride.campus_id == current_user.campus_id,
        Ride.creator_id != current_user.id
    ).all()

    result = []

    for ride in rides:
        data = {
            "id": ride.id,
            "source": ride.source,
            "destination": ride.destination,
            "time": ride.time,
            "seats": ride.seats,
            "vehicle_type": ride.vehicle_type,
            "gender_preference": ride.gender_preference,
            "cost": ride.cost,
        }

        if ride.is_name_visible:
            data["creator_id"] = ride.creator_id
        else:
            data["creator"] = "Hidden User"

        result.append(data)

    return result

@router.get("/my-rides")
def get_my_rides(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    rides = db.query(Ride).filter(
        Ride.creator_id == current_user.id
    ).all()

    return rides

@router.post("/complete-ride")
def complete_ride(
    ride_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    ride = db.query(Ride).filter(Ride.id == ride_id).first()

    if not ride:
        raise HTTPException(status_code=404, detail="Ride not found")

    if ride.creator_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not allowed")

    ride.status = "completed"
    db.commit()

    return {"message": "Ride marked as completed"}

@router.get("/{ride_id}")
def get_single_ride(
    ride_id: int,
    db: Session = Depends(get_db)
):

    ride = db.query(Ride).filter(
        Ride.id == ride_id
    ).first()

    if not ride:
        raise HTTPException(
            status_code=404,
            detail="Ride not found"
        )

    return ride