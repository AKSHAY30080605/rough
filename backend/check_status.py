import sys
from uuid import UUID
sys.path.append('.')
from database import SessionLocal
from sqlalchemy import text

def check():
    db = SessionLocal()
    # Check NGO
    ngo_email = 'savithaks@gmail.com'
    ngo = db.execute(text("SELECT n.id, n.organization_name FROM ngos n JOIN users u ON n.user_id = u.id WHERE u.email = :email"), {"email": ngo_email}).fetchone()
    print(f"NGO check for {ngo_email}: {ngo}")
    
    # Check task
    task_id = '3c530376-0cae-4e88-b962-4e112f0455e4'
    task = db.execute(text("SELECT id, status, ngo_id, volunteer_id FROM tasks WHERE id = :id"), {"id": task_id}).fetchone()
    print(f"Task check: {task}")
    
    if task and ngo and task.ngo_id == ngo.id:
        print("MATCH: This task IS claimed by savithaks@gmail.com's NGO.")
    else:
        print("NO MATCH: The claimed NGO ID does not match the user's NGO ID.")

    # Check if TEST_MODE is really active in the running app context
    from config import settings
    print(f"Settings TEST_MODE: {settings.TEST_MODE}")
    
    # List other volunteers just in case
    other_vols = db.execute(text("SELECT email FROM users WHERE role = 'VOLUNTEER' LIMIT 5")).fetchall()
    print(f"Other potential volunteers: {[v[0] for v in other_vols]}")

if __name__ == "__main__":
    check()
