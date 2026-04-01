import sys
import asyncio
from uuid import UUID
sys.path.append('.')
from database import SessionLocal
from services.assignment import auto_assign_task

async def main():
    db = SessionLocal()
    
    # First, free up the volunteer if they are busy
    from models import Volunteer, VolunteerStatus
    vol_email = 'volunteer_c2ab0e7e@test.com'
    from models import User
    user = db.query(User).filter(User.email == vol_email).first()
    if user and user.volunteer:
        v = user.volunteer
        print(f"Volunteer {vol_email} current status: {v.status}, task: {v.current_task_id}")
        v.current_task_id = None
        v.status = VolunteerStatus.ONLINE
        db.commit()
        print(f"Volunteer {vol_email} is now FREE.")

    task_id = UUID('3c530376-0cae-4e88-b962-4e112f0455e4')
    volunteer = await auto_assign_task(task_id, db)
    if volunteer:
        print(f"Successfully assigned task {task_id} to volunteer {volunteer.id}")
    else:
        print(f"Failed to assign task {task_id}")

if __name__ == "__main__":
    asyncio.run(main())
