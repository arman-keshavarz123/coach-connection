from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from sqlalchemy import or_
from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime, timedelta
import models
from database import SessionLocal, engine
from auth import (
    get_password_hash, verify_password, create_access_token,
    get_current_user, get_current_instructor
)

# Create the database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# PERMISSION SETTINGS (CORS)
# This allows your Next.js frontend to talk to this Python backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic schemas for Instructor
class InstructorResponse(BaseModel):
    id: int
    name: str
    bio: str
    activity: str
    rate: int

    class Config:
        from_attributes = True

# Pydantic schemas for Booking
class BookingCreate(BaseModel):
    instructor_id: int
    student_name: str
    student_email: EmailStr
    student_phone: Optional[str] = None
    booking_date: datetime
    duration_hours: int = 1
    message: Optional[str] = None

class BookingResponse(BaseModel):
    id: int
    instructor_id: int
    student_name: str
    student_email: str
    student_phone: Optional[str]
    booking_date: datetime
    duration_hours: int
    message: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

# Pydantic schemas for Authentication
class UserSignup(BaseModel):
    email: EmailStr
    password: str
    name: str
    bio: str
    activity: str
    rate: int

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
    user_id: int
    instructor_id: Optional[int] = None

class InstructorUpdate(BaseModel):
    name: Optional[str] = None
    bio: Optional[str] = None
    activity: Optional[str] = None
    rate: Optional[int] = None

# Dependency to get database access
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 1. Endpoint to Search Instructors
@app.get("/instructors/", response_model=List[InstructorResponse])
def search_instructors(search: str = "", db: Session = Depends(get_db)):
    query = db.query(models.Instructor)
    if search:
        # Strip whitespace and search both name and activity (case insensitive)
        search_term = search.strip()
        if search_term:
            # Use OR to search in both name and activity fields
            query = query.filter(
                or_(
                    models.Instructor.name.ilike(f"%{search_term}%"),
                    models.Instructor.activity.ilike(f"%{search_term}%")
                )
            )
    return query.all()

# 2. Endpoint to get a single instructor by ID
@app.get("/instructors/{instructor_id}", response_model=InstructorResponse)
def get_instructor(instructor_id: int, db: Session = Depends(get_db)):
    instructor = db.query(models.Instructor).filter(models.Instructor.id == instructor_id).first()
    if instructor is None:
        raise HTTPException(status_code=404, detail="Instructor not found")
    return instructor

# 3. Endpoint to create a booking
@app.post("/bookings/", response_model=BookingResponse)
def create_booking(booking: BookingCreate, db: Session = Depends(get_db)):
    # Verify instructor exists
    instructor = db.query(models.Instructor).filter(models.Instructor.id == booking.instructor_id).first()
    if instructor is None:
        raise HTTPException(status_code=404, detail="Instructor not found")
    
    # Create booking
    # Pydantic already parses the datetime string, so booking.booking_date is already a datetime object
    db_booking = models.Booking(
        instructor_id=booking.instructor_id,
        student_name=booking.student_name,
        student_email=str(booking.student_email),  # Convert EmailStr to string
        student_phone=booking.student_phone,
        booking_date=booking.booking_date,
        duration_hours=booking.duration_hours,
        message=booking.message
    )
    db.add(db_booking)
    db.commit()
    db.refresh(db_booking)
    return db_booking

# 4. Authentication Endpoints
@app.post("/auth/signup", response_model=Token)
def signup(user_data: UserSignup, db: Session = Depends(get_db)):
    # Check if email already exists
    existing_user = db.query(models.User).filter(models.User.email == user_data.email).first()
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create instructor profile
    instructor = models.Instructor(
        name=user_data.name,
        bio=user_data.bio,
        activity=user_data.activity,
        rate=user_data.rate
    )
    db.add(instructor)
    db.flush()  # Get the instructor ID
    
    # Create user account
    user = models.User(
        email=user_data.email,
        password_hash=get_password_hash(user_data.password),
        instructor_id=instructor.id
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    # Create access token
    access_token = create_access_token(data={"sub": user.id})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.id,
        "instructor_id": instructor.id
    }

@app.post("/auth/login", response_model=Token)
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    # Find user by email (OAuth2PasswordRequestForm uses username field for email)
    user = db.query(models.User).filter(models.User.email == form_data.username).first()
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="No account found with this email address",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not verify_password(form_data.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="User account is inactive"
        )
    
    # Create access token
    access_token = create_access_token(data={"sub": user.id})
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user_id": user.id,
        "instructor_id": user.instructor_id
    }

# 5. Instructor Management Endpoints
@app.get("/auth/me")
def get_current_user_info(current_user: models.User = Depends(get_current_user), db: Session = Depends(get_db)):
    instructor_data = None
    if current_user.instructor_id:
        instructor = db.query(models.Instructor).filter(models.Instructor.id == current_user.instructor_id).first()
        if instructor:
            instructor_data = {
                "id": instructor.id,
                "name": instructor.name,
                "bio": instructor.bio,
                "activity": instructor.activity,
                "rate": instructor.rate
            }
    return {
        "id": current_user.id,
        "email": current_user.email,
        "instructor_id": current_user.instructor_id,
        "instructor": instructor_data
    }

@app.get("/instructor/bookings", response_model=List[BookingResponse])
def get_my_bookings(instructor: models.Instructor = Depends(get_current_instructor), db: Session = Depends(get_db)):
    bookings = db.query(models.Booking).filter(
        models.Booking.instructor_id == instructor.id
    ).order_by(models.Booking.booking_date.desc()).all()
    return bookings

@app.put("/instructor/profile", response_model=InstructorResponse)
def update_instructor_profile(
    profile_update: InstructorUpdate,
    instructor: models.Instructor = Depends(get_current_instructor),
    db: Session = Depends(get_db)
):
    # Update only provided fields
    if profile_update.name is not None:
        instructor.name = profile_update.name
    if profile_update.bio is not None:
        instructor.bio = profile_update.bio
    if profile_update.activity is not None:
        instructor.activity = profile_update.activity
    if profile_update.rate is not None:
        instructor.rate = profile_update.rate
    
    db.commit()
    db.refresh(instructor)
    return instructor

@app.get("/instructor/profile", response_model=InstructorResponse)
def get_my_profile(instructor: models.Instructor = Depends(get_current_instructor)):
    return instructor

# 6. Endpoint to check if server is running
@app.get("/")
def read_root():
    return {"status": "Server is running"}