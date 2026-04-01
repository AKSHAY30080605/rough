import sys
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from datetime import datetime, timedelta
import uuid

# Add backend to path for imports
sys.path.append(os.getcwd())

from config import settings
from models import Donor, Task, TaskStatus, FoodType
from utils.spatial import create_point
from utils.qr_generator import generate_pickup_delivery_tokens

def create_fresh_donation():
    db_url = settings.DATABASE_URL
    if db_url.startswith("postgresql+psycopg2://"):
        db_url = db_url.replace("postgresql+psycopg2://", "postgresql+psycopg://", 1)
    elif db_url.startswith("postgresql://"):
        db_url = db_url.replace("postgresql://", "postgresql+psycopg://", 1)
        
    engine = create_engine(db_url)
    Session = sessionmaker(bind=engine)
    session = Session()

    # Get a donor to associate with
    donor = session.query(Donor).first()
    if not donor:
        print("Error: No donor found in database to create a task for.")
        session.close()
        return

    pickup_token, delivery_token = generate_pickup_delivery_tokens()
    
    # Coordinates (0, 0) to ensure visibility regardless of filtering
    lat, lng = 0.0, 0.0
    
    new_task = Task(
        donor_id=donor.id,
        pickup_location=create_point(lat, lng),
        food_type=FoodType.VEG,
        quantity_kg=15.5,
        description="Fresh Test Donation for NGO Verification",
        requires_cooling=False,
        expiry_time=datetime.utcnow() + timedelta(days=365), # 1 year expiry to avoid any timezone issues
        pickup_token=pickup_token,
        delivery_token=delivery_token,
        status=TaskStatus.PENDING,
        created_at=datetime.utcnow()
    )

    try:
        session.add(new_task)
        session.commit()
        print(f"Successfully created fresh test donation!")
        print(f"Task ID: {new_task.id}")
        print(f"Expiry: {new_task.expiry_time}")
    except Exception as e:
        session.rollback()
        print(f"Error creating task: {e}")
    finally:
        session.close()

if __name__ == "__main__":
    create_fresh_donation()
