import sys
import os
import time
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

# Add backend to path for imports
sys.path.append(os.getcwd())

from config import settings
from models import User, NGO, Task, TaskStatus, VerificationStatus

def diagnose():
    db_url = settings.DATABASE_URL
    if db_url.startswith("postgresql+psycopg2://"):
        db_url = db_url.replace("postgresql+psycopg2://", "postgresql+psycopg://", 1)
    elif db_url.startswith("postgresql://"):
        db_url = db_url.replace("postgresql://", "postgresql+psycopg://", 1)
        
    print(f"Connecting to: {db_url.split('@')[-1]}") # Print host only for security
    
    try:
        engine = create_engine(db_url, connect_args={"connect_timeout": 10})
        Session = sessionmaker(bind=engine)
        session = Session()

        print("--- User & NGO Status ---")
        users = session.query(User).filter(User.role == 'NGO').all()
        if not users:
            print("No NGO users found.")
        for u in users:
            ngo = session.query(NGO).filter(NGO.user_id == u.id).first()
            if ngo:
                res = session.execute(text(f"SELECT ST_X(location::geometry), ST_Y(location::geometry) FROM ngos WHERE id = '{ngo.id}'")).fetchone()
                lng, lat = res if res else (0, 0)
                print(f"User: {u.email} | NGO: {ngo.organization_name}")
                print(f"Status: {ngo.verification_status} | Loc: ({lat}, {lng})")
            else:
                print(f"User: {u.email} | Profile missing!")

        print("\n--- Pending Tasks ---")
        tasks = session.query(Task).filter(Task.status == TaskStatus.PENDING).all()
        print(f"Total Pending Tasks: {len(tasks)}")
        for t in tasks:
            res = session.execute(text(f"SELECT ST_X(pickup_location::geometry), ST_Y(pickup_location::geometry) FROM tasks WHERE id = '{t.id}'")).fetchone()
            lng, lat = res if res else (0, 0)
            print(f"Task: {t.id} | Qty: {t.quantity_kg}kg | Expiry: {t.expiry_time}")
            print(f"Loc: ({lat}, {lng}) | Assigned NGO: {t.ngo_id}")

        session.close()
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    diagnose()
