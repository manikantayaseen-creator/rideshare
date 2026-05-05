from datetime import datetime, timedelta
from app.database import SessionLocal
from app.models import Ride

def expire_rides():
    db = SessionLocal()

    now = datetime.utcnow()

    rides = db.query(Ride).filter(Ride.status == "active").all()

    for ride in rides:
        # simple logic: expire if older than 6 hours
        if ride.ride_datetime and ride.ride_datetime < now - timedelta(hours=6):
            ride.status = "expired"

    db.commit()
    db.close()
