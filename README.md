# Coach Connection - MVP

A platform connecting students with coaches and instructors for various activities.

## Tech Stack

- **Frontend**: Next.js 16, React 19, TypeScript, Tailwind CSS
- **Backend**: FastAPI, SQLAlchemy, SQLite
- **Database**: SQLite (coach.db)

## Setup Instructions

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Seed the database with sample data:
```bash
python seed.py
```

5. Start the FastAPI server:
```bash
uvicorn main:app --reload
```

The backend will run on `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will run on `http://localhost:3000`

## Features

- **Search Instructors**: Search for coaches by activity/category
- **Browse All**: View all available instructors
- **Responsive Design**: Works on desktop and mobile devices

## API Endpoints

- `GET /` - Health check endpoint
- `GET /instructors/` - Get all instructors
- `GET /instructors/?category={category}` - Search instructors by category

## Database Schema

The `Instructor` model includes:
- `id`: Primary key
- `name`: Instructor's name
- `bio`: Biography/description
- `activity`: Activity/category (e.g., "Piano", "Boxing")
- `rate`: Hourly rate in dollars

## Development

To add new instructors, you can:
1. Modify `backend/seed.py` and run it again
2. Use the FastAPI interactive docs at `http://localhost:8000/docs` to create new entries
3. Directly modify the SQLite database

## Next Steps for Full Product

- User authentication (students and instructors)
- Booking system
- Payment integration
- Instructor profiles with photos
- Reviews and ratings
- Messaging system
- Calendar/scheduling

