import sys
import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from datetime import datetime

sys.path.append(os.getcwd())

from config import settings
from models import User, NGO, Task, TaskStatus, VerificationStatus
from utils.spatial import extract_coordinates, calculate_distance_km

def simulate_ngo_query(email):
    db_url = settings.DATABASE_URL
    if db_url.startswith("postgresql+psycopg2://"):
        db_url = db_url.replace("postgresql+psycopg2://", "postgresql+psycopg://", 1)
    elif db_url.startswith("postgresql://"):
        db_url = db_url.replace("postgresql://", "postgresql+psycopg://", 1)
        
    engine = create_engine(db_url)
    Session = sessionmaker(bind=engine)
    session = Session()

    user = session.query(User).filter(User.email == email).first()
    if not user:
        print(f"Error: User {email} not found")
        return

    ngo = session.query(NGO).filter(NGO.user_id == user.id).first()
    if not ngo:
        print(f"Error: NGO profile for {email} not found")
        return

    print(f"--- Simulating for NGO: {ngo.organization_name} ---")
    print(f"Status: {ngo.verification_status}")
    
    ngo_lat, ngo_lng = extract_coordinates(ngo.location)
    print(f"NGO Location: ({ngo_lat}, {ngo_lng})")

    # The logic in ngos.py
    is_at_zero = abs(ngo_lat or 0) < 0.1 and abs(ngo_lng or 0) < 0.1
    print(f"Bypassing location filter? {is_at_zero}")

    tasks = session.query(Task).filter(
        Task.status == TaskStatus.PENDING,
        Task.ngo_id == None
    ).all()

    print(f"\nTotal Pending & Unassigned Tasks in DB: {len(tasks)}")
    
    returned_count = 0
    now = datetime.utcnow()

    for t in tasks:
        t_lat, t_lng = extract_coordinates(t.pickup_location)
        dist = calculate_distance_km(ngo_lat or 0, ngo_lng or 0, t_lat or 0, t_lng or 0)
        is_expired = t.expiry_time < now if t.expiry_time else False
        
        visible = False
        if is_at_zero:
            visible = True
        elif dist <= 10.0:
            visible = True
            
        print(f"Task {t.id}: Dist={dist}km | Expired={is_expired} | Visible={visible}")
        if visible and not is_expired:
            returned_count += 1

    print(f"\nFINAL RESULT: Backend would return {returned_count} tasks to this NGO.")
    session.close()

if __name__ == "__main__":
    simulate_ngo_query("savithaks@gmail.com")
