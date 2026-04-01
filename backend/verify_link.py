import sys
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

sys.path.append(os.getcwd())

from config import settings
from models import User, NGO

def verify_link(email):
    db_url = settings.DATABASE_URL
    if db_url.startswith("postgresql+psycopg2://"):
        db_url = db_url.replace("postgresql+psycopg2://", "postgresql+psycopg://", 1)
    elif db_url.startswith("postgresql://"):
        db_url = db_url.replace("postgresql://", "postgresql+psycopg://", 1)
        
    engine = create_engine(db_url)
    Session = sessionmaker(bind=engine)
    session = Session()

    user = session.query(User).filter(User.email == email).first()
    if user:
        print(f"User: {user.email} | ID: {user.id} | Role: {user.role}")
        ngo = session.query(NGO).filter(NGO.user_id == user.id).first()
        if ngo:
            print(f"NGO linked to user: {ngo.organization_name} | NGO ID: {ngo.id} | Status: {ngo.verification_status}")
        else:
            print("No NGO profile found for this user ID.")
            # Check if NGO exists with a different user ID but similar name?
            all_ngos = session.query(NGO).all()
            for n in all_ngos:
                 if n.organization_name.lower() in email.lower() or email.split('@')[0] in n.organization_name.lower():
                     print(f"Found similar NGO: {n.organization_name} | User ID: {n.user_id}")
    else:
        print(f"User {email} not found.")
    session.close()

if __name__ == "__main__":
    verify_link("savithaks@gmail.com")
