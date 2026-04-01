from database import engine
from sqlalchemy import text

def drop_constraints():
    with engine.connect() as conn:
        print("Dropping unique constraints on tasks table...")
        try:
            # We need to find the constraint names. 
            # Often they are named like 'tasks_pickup_token_key'
            conn.execute(text("ALTER TABLE tasks DROP CONSTRAINT IF EXISTS tasks_pickup_token_key"))
            conn.execute(text("ALTER TABLE tasks DROP CONSTRAINT IF EXISTS tasks_delivery_token_key"))
            conn.commit()
            print("Successfully dropped constraints.")
        except Exception as e:
            print(f"Error dropping constraints: {e}")
            conn.rollback()

if __name__ == "__main__":
    drop_constraints()
