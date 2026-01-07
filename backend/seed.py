from sqlalchemy.orm import Session
from database import SessionLocal, engine
import models

# FIX: Create the database tables if they don't exist yet
models.Base.metadata.create_all(bind=engine)

# Initialize DB connection
db = SessionLocal()

# Check if data exists already
if db.query(models.Instructor).count() == 0:
    print("Seeding database with fake instructors...")
    
    instructors = [
        models.Instructor(name="Sarah Jenkins", bio="Concert pianist with 15 years teaching experience.", activity="Piano", rate=60),
        models.Instructor(name="Mike Tyson", bio="Former pro boxer offering beginner lessons.", activity="Boxing", rate=150),
        models.Instructor(name="Chef Ramsay", bio="Learn to cook without being yelled at (mostly).", activity="Cooking", rate=200),
        models.Instructor(name="Serena W.", bio="Tennis champion coaching advanced players.", activity="Tennis", rate=300),
        models.Instructor(name="John Doe", bio="Friendly neighborhood guitar teacher.", activity="Guitar", rate=40),
    ]

    db.add_all(instructors)
    db.commit()
    print("Database populated successfully!")
else:
    print("Database already has data.")

db.close()