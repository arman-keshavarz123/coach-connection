"""
Quick script to check if users exist in the database
Run this to see what users are in your database
"""
from database import SessionLocal
import models

db = SessionLocal()

print("=" * 50)
print("Users in Database:")
print("=" * 50)

users = db.query(models.User).all()
if not users:
    print("No users found in database!")
    print("\nTo create a user, use the signup page at http://localhost:3000/auth/signup")
else:
    for user in users:
        print(f"\nEmail: {user.email}")
        print(f"User ID: {user.id}")
        print(f"Instructor ID: {user.instructor_id}")
        print(f"Is Active: {user.is_active}")
        
        if user.instructor_id:
            instructor = db.query(models.Instructor).filter(models.Instructor.id == user.instructor_id).first()
            if instructor:
                print(f"Instructor Name: {instructor.name}")
                print(f"Activity: {instructor.activity}")
                print(f"Rate: ${instructor.rate}/hour")
        else:
            print("⚠️  No instructor profile linked!")
        print("-" * 50)

print(f"\nTotal users: {len(users)}")
db.close()

