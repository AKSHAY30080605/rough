from database import SessionLocal
from models import User, Volunteer, VolunteerStatus

def create_volunteer_profile():
    db = SessionLocal()
    email = "volunteer@test.com"
    user = db.query(User).filter(User.email == email).first()
    
    if not user:
        print("Volunteer user not found!")
        return

    vol = db.query(Volunteer).filter(Volunteer.user_id == user.id).first()
    if vol:
        print("Volunteer profile already exists.")
        return
        
    new_vol = Volunteer(
        user_id=user.id,
        vehicle_type="Car",
        vehicle_plate="TEST-1234",
        capacity_kg=50.0,
        status=VolunteerStatus.OFFLINE
    )
    db.add(new_vol)
    db.commit()
    print("Created volunteer profile successfully!")

if __name__ == "__main__":
    create_volunteer_profile()
