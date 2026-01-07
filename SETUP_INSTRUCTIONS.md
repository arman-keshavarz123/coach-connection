# Setup Instructions - Coach Connection MVP

## Issues Fixed
1. ✅ Fixed SQLite DateTime default value handling
2. ✅ Added proper email validation dependency
3. ✅ Fixed datetime parsing in booking endpoint
4. ✅ Updated database models for proper relationships

## Step-by-Step Setup

### 1. Backend Setup

```bash
cd backend
```

**Install Python dependencies:**
```bash
pip install -r requirements.txt
```

**IMPORTANT: Delete the old database file to recreate with new schema:**
```bash
rm coach.db
```

**Seed the database with sample instructors:**
```bash
python seed.py
```

**Start the backend server:**
```bash
uvicorn main:app --reload
```

The backend will run on `http://localhost:8000`

You can verify it's working by visiting:
- `http://localhost:8000` - Should show `{"status": "Server is running"}`
- `http://localhost:8000/docs` - FastAPI interactive documentation

### 2. Frontend Setup

Open a **new terminal window** and:

```bash
cd frontend
```

**Install Node.js dependencies:**
```bash
npm install
```

**Start the frontend development server:**
```bash
npm run dev
```

The frontend will run on `http://localhost:3000`

## Testing the Application

1. **Home Page**: Visit `http://localhost:3000`
   - You should see all instructors loaded automatically
   - Try searching by name (e.g., "Sarah") or activity (e.g., "piano")

2. **Instructor Profile**: Click "View Profile & Book" on any instructor
   - You should see the instructor's details
   - Fill out the booking form and submit

3. **Booking**: After submitting a booking:
   - You should see a success message
   - The booking is saved to the database

## Troubleshooting

### Backend won't start
- Make sure you're in the `backend` directory
- Check that all dependencies are installed: `pip list`
- Make sure port 8000 is not in use

### Frontend can't connect to backend
- Make sure the backend is running on `http://localhost:8000`
- Check the browser console for CORS errors
- Verify the backend CORS settings allow `http://localhost:3000`

### Database errors
- Delete `coach.db` and run `python seed.py` again
- Make sure you're using Python 3.8+

### Booking form not submitting
- Check browser console for errors
- Verify the datetime format being sent
- Check backend logs for error messages

## API Endpoints

- `GET /` - Health check
- `GET /instructors/` - Get all instructors (optional `?search=term` query param)
- `GET /instructors/{id}` - Get instructor by ID
- `POST /bookings/` - Create a new booking

## Database Schema

**Instructors Table:**
- id, name, bio, activity, rate

**Bookings Table:**
- id, instructor_id, student_name, student_email, student_phone, booking_date, duration_hours, message, created_at

