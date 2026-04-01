import sys
import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

sys.path.append(os.getcwd())

from config import settings
from models import User, NGO, VerificationStatus

def check_ngos():
    db_url = settings.DATABASE_URL
    if db_url.startswith("postgresql+psycopg2://"):
        db_url = db_url.replace("postgresql+psycopg2://", "postgresql+psycopg://", 1)
    elif db_url.startswith("postgresql://"):
        db_url = db_url.replace("postgresql://", "postgresql+psycopg://", 1)
        
    engine = create_engine(db_url)
    Session = sessionmaker(bind=engine)
    session = Session()

    print("NGO Status Report:")
    users = session.query(User).filter(User.role == 'NGO').all()
    for u in users:
        ngo = session.query(NGO).filter(NGO.user_id == u.id).first()
        if ngo:
            print(f"Email: {u.email} | NGO: {ngo.organization_name} | Status: {ngo.verification_status}")
        else:
            print(f"Email: {u.email} | No NGO profile found.")
    session.close()

if __name__ == "__main__":
    check_ngos()
