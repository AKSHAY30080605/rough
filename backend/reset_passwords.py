from database import SessionLocal
from models import User
from utils.auth import get_password_hash

def reset_all_roles():
    db = SessionLocal()
    roles = ['DONOR', 'NGO', 'VOLUNTEER']
    credentials = {}
    
    for r in roles:
        user = db.query(User).filter(User.role == r).first()
        if user:
            user.hashed_password = get_password_hash('password123')
            db.add(user)
            credentials[r] = user.email
    db.commit()
    print("--- Credentials Ready ---")
    for r, email in credentials.items():
        print(f"{r}: {email} / password123")
    
if __name__ == "__main__":
    reset_all_roles()
