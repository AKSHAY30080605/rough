from database import SessionLocal
from models import Volunteer, Task, TaskStatus, VolunteerStatus, User
import sys

def cancel_current_task(email):
    db = SessionLocal()
    try:
        user = db.query(User).filter(User.email == email).first()
        if not user:
            print(f"User {email} not found")
            return
        
        volunteer = db.query(Volunteer).filter(Volunteer.user_id == user.id).first()
        if not volunteer:
            print(f"Volunteer profile for {email} not found")
            return
            
        print(f"Volunteer ID: {volunteer.id}, Status: {volunteer.status}, Current Task: {volunteer.current_task_id}")
        
        if volunteer.current_task_id:
            tid = volunteer.current_task_id
            task = db.query(Task).filter(Task.id == tid).first()
            if task:
                print(f"Found Task {tid}. Status: {task.status}")
                # Reset task
                task.status = TaskStatus.PENDING
                task.volunteer_id = None
                db.add(task)
                print(f"Reset Task {tid} to PENDING and removed volunteer")
            
            # Reset volunteer
            volunteer.status = VolunteerStatus.ONLINE
            volunteer.current_task_id = None
            db.add(volunteer)
            print(f"Reset Volunteer {email} to ONLINE")
            
            db.commit()
            print("Successfully cancelled task and reset volunteer.")
        else:
            print("No active task found for this volunteer.")
            
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    # Assuming the user is using the test volunteer
    cancel_current_task("volunteer@test.com")
