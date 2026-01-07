from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    instructor_id = Column(Integer, ForeignKey("instructors.id"), unique=True, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship to instructor
    instructor = relationship("Instructor", back_populates="user", uselist=False)

class Instructor(Base):
    __tablename__ = "instructors"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    bio = Column(String)
    activity = Column(String, index=True) # e.g. "Piano"
    rate = Column(Integer)
    
    # Relationship to user account
    user = relationship("User", back_populates="instructor", uselist=False)
    # Relationship to bookings
    bookings = relationship("Booking", back_populates="instructor")

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    instructor_id = Column(Integer, ForeignKey("instructors.id"))
    student_name = Column(String, nullable=False)
    student_email = Column(String, nullable=False)
    student_phone = Column(String)
    booking_date = Column(DateTime, nullable=False)
    duration_hours = Column(Integer, default=1)
    message = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationship to instructor
    instructor = relationship("Instructor", back_populates="bookings")