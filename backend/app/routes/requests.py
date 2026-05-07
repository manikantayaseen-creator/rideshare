from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.utils.dependencies import get_current_user
from app.models import RideRequest, Ride, User



router = APIRouter()

def get_db():
    db = SessionLocal()
    yield db
    db.close()

@router.post("/request-ride")
def request_ride(
    ride_id: int,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    # prevent duplicate request
    existing = db.query(RideRequest).filter(
        RideRequest.ride_id == ride_id,
        RideRequest.user_id == current_user.id
    ).first()

    if existing:
        raise HTTPException(status_code=400, detail="Already requested")

    request = RideRequest(
        ride_id=ride_id,
        user_id=current_user.id
    )

    db.add(request)
    db.commit()

    return {"message": "Request sent"}

@router.get("/my-requests")
def get_requests(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    rides = db.query(Ride).filter(Ride.creator_id == current_user.id).all()

    ride_ids = [r.id for r in rides]

    requests = db.query(RideRequest).filter(
        RideRequest.ride_id.in_(ride_ids)
    ).all()

    return requests

@router.post("/update-request")
def update_request(
    request_id: int,
    status: str,
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    request = db.query(RideRequest).filter(
        RideRequest.id == request_id
    ).first()

    if not request:
        raise HTTPException(status_code=404, detail="Request not found")

    request.status = status
    db.commit()

    return {"message": f"Request {status}"}

@router.get("/ride-requests")
def get_ride_requests(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    rides = db.query(Ride).filter(
        Ride.creator_id == current_user.id
    ).all()

    ride_ids = [ride.id for ride in rides]

    requests = db.query(RideRequest).filter(
        RideRequest.ride_id.in_(ride_ids)
    ).all()

    return requests     

@router.post("/accept-request")
def accept_request(
    request_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    request = db.query(RideRequest).filter(
        RideRequest.id == request_id
    ).first()

    if not request:
        raise HTTPException(status_code=404, detail="Request not found")

    request.status = "accepted"

    ride = db.query(Ride).filter(
        Ride.id == request.ride_id
    ).first()

    if ride.seats <= 0:
        raise HTTPException(
            status_code=400,
            detail="Ride is full"
        )

    ride.seats -= 1

    db.commit()

    return {"message": "Request accepted"}

@router.post("/reject-request")
def reject_request(
    request_id: int,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    request = db.query(RideRequest).filter(
        RideRequest.id == request_id
    ).first()

    if not request:
        raise HTTPException(status_code=404, detail="Request not found")

    request.status = "rejected"

    db.commit()

    return {"message": "Request rejected"}

@router.get("/chat-access")
def check_chat_access(
    ride_id: int,
    current_user: User = Depends(get_current_user),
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

    # ride creator allowed
    if ride.creator_id == current_user.id:
        return {"allowed": True}

    # accepted requester allowed
    request = db.query(RideRequest).filter(
        RideRequest.ride_id == ride_id,
        RideRequest.user_id == current_user.id,
        RideRequest.status == "accepted"
    ).first()

    if request:
        return {"allowed": True}

    return {"allowed": False}

@router.get("/joined-rides")
def get_joined_rides(
    current_user = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    requests = db.query(RideRequest).filter(
        RideRequest.user_id == current_user.id,
        RideRequest.status == "accepted"
    ).all()

    rides = []

    for request in requests:

        ride = db.query(Ride).filter(
            Ride.id == request.ride_id
        ).first()

        if ride:
            rides.append(ride)

    return rides