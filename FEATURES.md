# Coach Connection - Complete Product Features

## 🎉 What's Been Built

You now have a **fully functional MVP** with complete instructor authentication and management system!

## ✨ Features

### For Students (Public)
- ✅ **Search & Browse Instructors** - Search by name or activity
- ✅ **View Instructor Profiles** - See detailed instructor information
- ✅ **Book Sessions** - Complete booking form with date/time selection
- ✅ **Real-time Cost Calculation** - See total cost based on duration

### For Instructors (Authenticated)
- ✅ **Sign Up** - Create instructor account with profile
- ✅ **Login** - Secure authentication with JWT tokens
- ✅ **Dashboard** - View all bookings and profile summary
- ✅ **Profile Management** - Edit name, bio, activity, and rate
- ✅ **Booking Management** - See all student booking requests
- ✅ **Protected Routes** - Authentication required for instructor pages

## 🗂️ File Structure

### Backend
- `backend/models.py` - Database models (User, Instructor, Booking)
- `backend/main.py` - API endpoints
- `backend/auth.py` - Authentication utilities (JWT, password hashing)
- `backend/database.py` - Database configuration
- `backend/seed.py` - Database seeding script

### Frontend
- `frontend/app/page.tsx` - Home page (search & browse)
- `frontend/app/instructors/[id]/page.tsx` - Instructor profile & booking
- `frontend/app/auth/login/page.tsx` - Instructor login
- `frontend/app/auth/signup/page.tsx` - Instructor signup
- `frontend/app/instructor/dashboard/page.tsx` - Instructor dashboard
- `frontend/app/instructor/profile/page.tsx` - Edit profile

## 🔐 Authentication Flow

1. **Signup**: Instructor creates account → Gets JWT token → Redirected to dashboard
2. **Login**: Instructor logs in → Gets JWT token → Redirected to dashboard
3. **Protected Routes**: Token stored in localStorage, sent with API requests
4. **Auto-redirect**: Unauthenticated users redirected to login

## 📡 API Endpoints

### Public Endpoints
- `GET /` - Health check
- `GET /instructors/` - List/search instructors
- `GET /instructors/{id}` - Get instructor details
- `POST /bookings/` - Create booking (public)

### Authentication Endpoints
- `POST /auth/signup` - Create instructor account
- `POST /auth/login` - Login (OAuth2 form data)

### Protected Endpoints (Require JWT Token)
- `GET /auth/me` - Get current user info
- `GET /instructor/profile` - Get instructor profile
- `PUT /instructor/profile` - Update instructor profile
- `GET /instructor/bookings` - Get instructor's bookings

## 🚀 Setup Instructions

### 1. Backend Setup

```bash
cd backend

# Install dependencies
pip install -r requirements.txt

# Delete old database (if exists) to recreate with new schema
rm coach.db

# Seed database (optional - creates sample instructors)
python seed.py

# Start server
uvicorn main:app --reload
```

### 2. Frontend Setup

```bash
cd frontend

# Install dependencies (if not already done)
npm install

# Start development server
npm run dev
```

## 🧪 Testing the Application

### Test Student Flow
1. Visit `http://localhost:3000`
2. Search for instructors
3. Click "View Profile & Book"
4. Fill out booking form
5. Submit booking

### Test Instructor Flow
1. Click "For Instructors" → "Create Account"
2. Fill out signup form
3. You'll be logged in and redirected to dashboard
4. View your bookings
5. Edit your profile
6. Logout and login again to test login flow

## 🔑 Default Test Accounts

After running `seed.py`, you'll have sample instructors, but they won't have user accounts. Create your own instructor account through the signup page.

## 📝 Important Notes

1. **Database Migration**: The database schema has changed. You MUST delete `coach.db` and let it recreate, or run migrations.

2. **JWT Tokens**: Tokens are stored in localStorage and expire after 30 days.

3. **Password Security**: Passwords are hashed using bcrypt before storage.

4. **CORS**: Backend is configured to allow requests from `http://localhost:3000`.

5. **Production Ready**: For production, change the `SECRET_KEY` in `backend/auth.py` to a secure random string.

## 🎯 Next Steps (Future Enhancements)

- Email notifications for new bookings
- Calendar integration
- Payment processing
- Reviews and ratings
- Instructor availability management
- Student accounts and booking history
- Admin dashboard
- Search filters (price range, rating, etc.)

## 🐛 Troubleshooting

### "Could not validate credentials"
- Token expired or invalid
- Logout and login again

### "User is not an instructor"
- User account exists but no instructor profile linked
- Check database relationships

### Database errors
- Delete `coach.db` and restart backend
- Make sure all migrations are applied

### CORS errors
- Verify backend is running on port 8000
- Check CORS settings in `main.py`

## 📊 Database Schema

**Users Table**
- id, email, password_hash, instructor_id, is_active, created_at

**Instructors Table**
- id, name, bio, activity, rate

**Bookings Table**
- id, instructor_id, student_name, student_email, student_phone, booking_date, duration_hours, message, created_at

All tables are properly linked with foreign keys and relationships.

