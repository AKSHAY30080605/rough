from database import SessionLocal
from models import User
from utils.auth import verify_password

def find_working_credentials():
    db = SessionLocal()
    passwords_to_test = ["password123", "test123", "Akshay@20058"]
    roles = ['DONOR', 'NGO', 'VOLUNTEER']
    
    found = {}
    
    for r in roles:
        users = db.query(User).filter(User.role == r).order_by(User.created_at.desc()).limit(10).all()
        for u in users:
            for p in passwords_to_test:
                try:
                    if verify_password(p, u.hashed_password):
                        found[r] = (u.email, p)
                        break
                except Exception:
                    pass
            if r in found:
                break
                
    print("--- Found Credentials ---")
    for r, creds in found.items():
        print(f"{r}: {creds[0]} / {creds[1]}")
        
if __name__ == "__main__":
    find_working_credentials()
