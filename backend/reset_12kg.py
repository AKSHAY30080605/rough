from database import SessionLocal
from models import Task, TaskStatus, Volunteer, VolunteerStatus
import uuid

def reset_12kg_task():
    db = SessionLocal()
    try:
        # Find the 12kg task
        task = db.query(Task).filter(Task.quantity_kg == 12.0).first()
        if not task:
            print("Task not found")
            return
            
        print(f"Resetting Task {task.id}. Current status: {task.status}")
        
        # Reset task
        task.status = TaskStatus.PENDING
        vol_id = task.volunteer_id
        task.volunteer_id = None
        task.ngo_id = None # Ensure it's not claimed
        
        # Reset volunteer if assigned
        if vol_id:
            v = db.query(Volunteer).filter(Volunteer.id == vol_id).first()
            if v:
                v.status = VolunteerStatus.ONLINE
                v.current_task_id = None
                print(f"Reset Volunteer {v.id} to ONLINE")
        
        db.commit()
        print("Successfully reset task to PENDING.")
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    reset_12kg_task()
