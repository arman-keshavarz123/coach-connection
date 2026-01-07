# How Coach Connection Works

## 🎯 What Actually Works

This is a **fully functional MVP** with complete end-to-end functionality. Here's what works and how:

---

## 📱 For Students (Public Access)

### 1. **Browse & Search Instructors** ✅
- **What it does**: Shows all available instructors on the home page
- **How it works**: 
  - Frontend calls `GET /instructors/` on page load
  - Backend queries SQLite database and returns all instructors
  - Results display in a grid with name, activity, rate, and bio
- **Search functionality**:
  - Type in search box (by name OR activity)
  - Frontend calls `GET /instructors/?search=term`
  - Backend searches both `name` and `activity` fields (case-insensitive)
  - Results update in real-time

### 2. **View Instructor Profile** ✅
- **What it does**: Shows detailed instructor information
- **How it works**:
  - Click "View Profile & Book" on any instructor card
  - Frontend calls `GET /instructors/{id}`
  - Backend returns instructor details
  - Profile page displays: name, bio, activity, hourly rate

### 3. **Book a Session** ✅
- **What it does**: Students can submit booking requests
- **How it works**:
  - Fill out booking form (name, email, phone, date, time, duration, message)
  - Frontend combines date + time into ISO datetime string
  - Sends `POST /bookings/` with booking data
  - Backend:
    - Validates instructor exists
    - Creates Booking record in database
    - Returns booking confirmation
  - Success message appears
  - Booking is saved and visible to instructor

---

## 👨‍🏫 For Instructors (Authentication Required)

### 4. **Sign Up** ✅
- **What it does**: Creates new instructor account
- **How it works**:
  - Fill out signup form (email, password, name, bio, activity, rate)
  - Frontend sends `POST /auth/signup` with all data
  - Backend:
    - Checks if email already exists
    - Creates Instructor profile in database
    - Creates User account with hashed password (bcrypt)
    - Links User to Instructor via `instructor_id`
    - Generates JWT token
    - Returns token + user info
  - Frontend stores token in localStorage
  - Auto-redirects to dashboard

### 5. **Login** ✅
- **What it does**: Authenticates existing instructor
- **How it works**:
  - Enter email and password
  - Frontend sends `POST /auth/login` (OAuth2 form data)
  - Backend:
    - Finds user by email
    - Verifies password hash matches
    - Checks if account is active
    - Generates JWT token
    - Returns token + user info
  - Frontend stores token in localStorage
  - Auto-redirects to dashboard

### 6. **Dashboard** ✅
- **What it does**: Shows instructor profile summary and all bookings
- **How it works**:
  - Page loads, checks for token in localStorage
  - If no token → redirects to login
  - If token exists:
    - Calls `GET /instructor/profile` with `Authorization: Bearer {token}`
    - Backend validates JWT token
    - Returns instructor profile
    - Calls `GET /instructor/bookings` with token
    - Backend returns all bookings for this instructor
  - Displays:
    - Profile summary (activity, rate, bio)
    - List of all bookings with student details, date, time, cost
  - Each booking shows: student name, email, phone, scheduled time, duration, message

### 7. **Edit Profile** ✅
- **What it does**: Update instructor information
- **How it works**:
  - Loads current profile data
  - Form pre-filled with existing values
  - On submit, sends `PUT /instructor/profile` with token
  - Backend:
    - Validates token
    - Updates only fields that changed
    - Saves to database
    - Returns updated profile
  - Success message appears
  - Changes reflect immediately

---

## 🔐 Authentication System

### JWT Token Flow:
1. **Signup/Login** → Backend generates JWT token
2. **Token Storage** → Frontend saves in `localStorage`
3. **Protected Requests** → Frontend sends token in `Authorization: Bearer {token}` header
4. **Token Validation** → Backend decodes JWT, verifies signature, gets user ID
5. **Authorization** → Backend checks if user has instructor profile
6. **Response** → Returns data or 401/403 error

### Password Security:
- Passwords are **hashed with bcrypt** before storage
- Never stored in plain text
- Verification compares hash, not actual password

---

## 💾 Database Structure

### Three Main Tables:

1. **Users Table**
   - Stores login credentials (email, password_hash)
   - Links to instructor via `instructor_id`
   - Tracks account status (`is_active`)

2. **Instructors Table**
   - Public profile information
   - Name, bio, activity, rate
   - Linked to User account

3. **Bookings Table**
   - Student booking requests
   - Links to instructor via `instructor_id`
   - Stores: student info, date/time, duration, message
   - Tracks when booking was created

### Relationships:
- User → Instructor (one-to-one)
- Instructor → Bookings (one-to-many)

---

## 🔄 Complete User Flows

### Student Booking Flow:
1. Visit homepage → See all instructors
2. Search for "Piano" → See piano instructors
3. Click "View Profile & Book" → See instructor details
4. Fill booking form → Submit
5. Booking saved to database
6. Instructor sees booking in dashboard

### Instructor Onboarding Flow:
1. Click "For Instructors" → Go to signup
2. Fill out form → Create account
3. Auto-logged in → Redirected to dashboard
4. See empty bookings list
5. Edit profile if needed
6. Share profile link → Students can book

### Instructor Daily Use Flow:
1. Login with email/password
2. View dashboard → See new bookings
3. See student contact info, scheduled time
4. Edit profile → Update rate or bio
5. Logout when done

---

## 🛠️ Technical Stack

### Backend:
- **FastAPI** - Python web framework
- **SQLAlchemy** - Database ORM
- **SQLite** - Database (file-based, easy setup)
- **JWT** - Token-based authentication
- **bcrypt** - Password hashing

### Frontend:
- **Next.js 16** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **React Hooks** - State management

---

## ✅ What's Fully Functional

- ✅ User registration and authentication
- ✅ Instructor profile creation
- ✅ Public instructor browsing
- ✅ Search functionality (name + activity)
- ✅ Booking submission
- ✅ Booking management (instructor view)
- ✅ Profile editing
- ✅ Protected routes (require login)
- ✅ Token-based authentication
- ✅ Password security (hashing)
- ✅ Real-time cost calculation
- ✅ Form validation
- ✅ Error handling
- ✅ Success notifications

---

## 🚫 What's NOT Implemented (Future Features)

- ❌ Email notifications
- ❌ Payment processing
- ❌ Calendar integration
- ❌ Reviews/ratings
- ❌ Student accounts
- ❌ Booking cancellation
- ❌ Availability management
- ❌ Admin dashboard
- ❌ Search filters (price range, etc.)

---

## 🎯 Key Features Explained

### Why JWT Tokens?
- Stateless authentication (no server-side sessions)
- Works across multiple devices
- Secure (signed, can't be tampered with)
- Expires after 30 days (auto-logout)

### Why SQLite?
- No database server needed
- Easy setup (just a file)
- Perfect for MVP
- Can upgrade to PostgreSQL later

### Why bcrypt?
- Industry standard for password hashing
- Slow by design (prevents brute force)
- One-way encryption (can't reverse)

---

## 📊 Data Flow Example

**Student Books Instructor:**
```
Student fills form
  ↓
Frontend: POST /bookings/
  ↓
Backend: Validate instructor exists
  ↓
Backend: Create Booking record
  ↓
Backend: Save to database
  ↓
Backend: Return success
  ↓
Frontend: Show success message
  ↓
Instructor: See booking in dashboard
```

**Instructor Logs In:**
```
Instructor enters credentials
  ↓
Frontend: POST /auth/login
  ↓
Backend: Find user by email
  ↓
Backend: Verify password hash
  ↓
Backend: Generate JWT token
  ↓
Backend: Return token
  ↓
Frontend: Save token to localStorage
  ↓
Frontend: Redirect to dashboard
  ↓
Frontend: GET /instructor/bookings (with token)
  ↓
Backend: Validate token → Return bookings
```

---

This is a **production-ready MVP** - all core functionality works end-to-end! 🎉

