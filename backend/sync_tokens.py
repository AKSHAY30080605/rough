from database import SessionLocal
from models import Task, NGO, Donor
import sys

def sync_tokens():
    db = SessionLocal()
    try:
        tasks = db.query(Task).all()
        print(f"Syncing tokens for {len(tasks)} tasks...")
        for t in tasks:
            updated = False
            donor = db.query(Donor).filter(Donor.id == t.donor_id).first()
            if donor and t.pickup_token != donor.qr_token:
                print(f"  Task {t.id}: Updating pickup_token to {donor.qr_token}")
                t.pickup_token = donor.qr_token
                updated = True
            
            if t.ngo_id:
                ngo = db.query(NGO).filter(NGO.id == t.ngo_id).first()
                if ngo and t.delivery_token != ngo.qr_token:
                    print(f"  Task {t.id}: Updating delivery_token to {ngo.qr_token}")
                    t.delivery_token = ngo.qr_token
                    updated = True
            
            if updated:
                db.add(t)
        
        db.commit()
        print("Done!")
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    sync_tokens()
