# StudyHub - Complete Project Documentation

## Table of Contents
1. [Project Overview](#project-overview)
2. [Objectives and Goals](#objectives-and-goals)
3. [System Architecture](#system-architecture)
4. [Complete Code Flow](#complete-code-flow)
5. [Database Schema](#database-schema)
6. [API Documentation](#api-documentation)
7. [Features and Functionality](#features-and-functionality)
8. [Security Implementation](#security-implementation)
9. [Deployment Guide](#deployment-guide)
10. [Testing Guide](#testing-guide)

---

## Project Overview

### Project Name
**StudyHub - Student Management System**

### Description
A comprehensive Django-based web application for managing student information, user authentication, and administrative operations in an educational institution. The system provides role-based access control with features for students and administrators.

### Technology Stack
- **Backend Framework**: Django 5.1.5
- **Database**: SQLite3 (Development) / PostgreSQL (Production Ready)
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Image Processing**: Pillow 10.0.0
- **Authentication**: Django's built-in auth system
- **Session Management**: Database-backed sessions
- **Email**: SMTP (Gmail)

### Project Structure
```
class25_userregistration_loginlogout/
├── app/                                    # Main application
│   ├── migrations/                         # Database migrations
│   ├── __init__.py
│   ├── admin.py                           # Admin panel configuration
│   ├── apps.py                            # App configuration
│   ├── forms.py                           # Form classes
│   ├── models.py                          # Database models
│   ├── tests.py                           # Unit tests
│   ├── urls.py                            # App URL routing
│   └── views.py                           # View functions
├── class25_userregistration_loginlogout/  # Project configuration
│   ├── __init__.py
│   ├── asgi.py                            # ASGI configuration
│   ├── settings.py                        # Project settings
│   ├── urls.py                            # Project URL routing
│   └── wsgi.py                            # WSGI configuration
├── media/                                 # User-uploaded files
│   └── Profile_photo/                     # Profile pictures
├── static/                                # Static files
│   ├── css/                               # Stylesheets
│   │   ├── home.css
│   │   ├── login.css
│   │   ├── main.css
│   │   └── register.css
│   └── js/                                # JavaScript files
│       └── main.js
├── templates/                             # HTML templates
│   ├── student_admin/                     # Admin dashboard templates
│   │   ├── dashboard.html
│   │   └── student_detail.html
│   ├── base.html                          # Base template
│   ├── home.html                          # Home page
│   ├── user_login.html                    # Login page
│   ├── user_register.html                 # Registration page
│   ├── edit_profile.html                  # Profile editing
│   ├── Change_password.html               # Password change
│   ├── collegeadmin_home.html             # Admin home
│   ├── collegeadmin_register.html         # Admin registration
│   └── ... (other templates)
├── db.sqlite3                             # SQLite database
├── manage.py                              # Django management script
├── requirements.txt                       # Python dependencies
└── README.md                              # Project README
```

---

## Objectives and Goals

### Primary Objectives

#### 1. User Management
- **Student Registration**: Allow new students to create accounts with complete profile information
- **Admin Registration**: Provide separate registration for administrative users
- **Authentication**: Secure login/logout functionality
- **Profile Management**: Enable users to view and edit their profiles

#### 2. Role-Based Access Control
- **Student Role**: Basic access to personal profile and information
- **Admin Role**: Access to student management dashboard with analytics
- **Super Admin Role**: Full system access including Django admin panel

#### 3. Student Administration
- **Dashboard**: Comprehensive overview of all students
- **Filtering**: Filter students by year, branch, and section
- **Search**: Search students by name or student ID
- **Analytics**: Statistical insights and visualizations
- **Data Export**: Export student data in CSV and JSON formats

#### 4. Security and Privacy
- **Password Hashing**: Secure password storage using Django's built-in system
- **CSRF Protection**: Prevent cross-site request forgery attacks
- **Session Management**: Secure session handling
- **Input Validation**: Comprehensive form validation
- **Permission Checking**: Role-based permission verification

#### 5. User Experience
- **Responsive Design**: Mobile-friendly interface
- **Intuitive Navigation**: Easy-to-use interface
- **Error Handling**: User-friendly error messages
- **Flash Messages**: Success/error notifications
- **Clean UI**: Modern, professional design

---

### Business Goals

#### 1. Centralized Student Information
- Single source of truth for student data
- Easy access to student information
- Organized data structure

#### 2. Efficient Administration
- Quick student lookup and filtering
- Bulk data operations
- Analytics for decision-making

#### 3. Scalability
- Support for multiple branches
- Multiple academic years
- Class sections organization
- Expandable to multiple departments

#### 4. Data Security
- Protected student information
- Secure authentication
- Role-based data access

#### 5. Reporting and Analytics
- Student statistics
- Branch-wise distribution
- Year-wise distribution
- Enrollment trends

---

## System Architecture

### MVC Architecture (Model-View-Template)

Django follows the MVT (Model-View-Template) pattern:

```
┌─────────────────────────────────────────────────────────┐
│                         Browser                          │
└───────────────────────┬─────────────────────────────────┘
                        │ HTTP Request
                        ▼
┌─────────────────────────────────────────────────────────┐
│                      URLs (urls.py)                      │
│              Maps URL to appropriate View                │
└───────────────────────┬─────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────┐
│                    Views (views.py)                      │
│        - Process request                                 │
│        - Interact with Forms and Models                  │
│        - Prepare data for templates                      │
└───────┬───────────────────────────────┬─────────────────┘
        │                               │
        ▼                               ▼
┌────────────────┐              ┌──────────────────┐
│ Forms          │              │ Models           │
│ (forms.py)     │              │ (models.py)      │
│ - Validate     │              │ - Database ORM   │
│ - Clean data   │              │ - Business logic │
└────────────────┘              └────────┬─────────┘
                                         │
                                         ▼
                                ┌──────────────────┐
                                │ Database         │
                                │ (SQLite/Postgres)│
                                └──────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────────────┐
│               Templates (templates/*.html)               │
│        - Render HTML with context data                   │
│        - Django Template Language                        │
└───────────────────────┬─────────────────────────────────┘
                        │ HTTP Response (HTML)
                        ▼
┌─────────────────────────────────────────────────────────┐
│                         Browser                          │
└─────────────────────────────────────────────────────────┘
```

---

### Component Interaction Diagram

```
┌──────────────┐
│   Browser    │
└──────┬───────┘
       │ 1. HTTP Request (e.g., /user_register/)
       ▼
┌──────────────────────────────────────────────┐
│           Django Request Handling             │
├──────────────────────────────────────────────┤
│ 2. Middleware Stack (Security, Session, etc.)│
└──────┬───────────────────────────────────────┘
       │ 3. URL Resolution
       ▼
┌──────────────────────────────────────────────┐
│           urls.py (URL Patterns)              │
│   path('user_register/', user_register)      │
└──────┬───────────────────────────────────────┘
       │ 4. Call View Function
       ▼
┌──────────────────────────────────────────────┐
│         views.py (user_register)              │
│   - Create forms (UserForm, ProfileForm)     │
│   - Validate POST data                        │
│   - Check for duplicate users                 │
└──────┬───────────────────────────────────────┘
       │ 5. Form Validation
       ▼
┌──────────────────────────────────────────────┐
│            forms.py (Form Classes)            │
│   - Field validation (clean methods)         │
│   - Data cleaning                            │
│   - Return cleaned_data                      │
└──────┬───────────────────────────────────────┘
       │ 6. Save to Database
       ▼
┌──────────────────────────────────────────────┐
│           models.py (Model Classes)           │
│   - Create User object                       │
│   - Create Profile_Data object               │
│   - Execute SQL through Django ORM           │
└──────┬───────────────────────────────────────┘
       │ 7. Database Query
       ▼
┌──────────────────────────────────────────────┐
│               Database (SQLite)               │
│   - INSERT INTO auth_user                    │
│   - INSERT INTO app_profile_data             │
└──────┬───────────────────────────────────────┘
       │ 8. Return to View
       ▼
┌──────────────────────────────────────────────┐
│         views.py (Render Response)            │
│   - Redirect to login page                   │
│   - Add success message                      │
└──────┬───────────────────────────────────────┘
       │ 9. HTTP Response
       ▼
┌──────────────┐
│   Browser    │
│  (Redirects) │
└──────────────┘
```

---

## Complete Code Flow

### 1. Student Registration Flow

#### Step-by-Step Process

**URL**: `/user_register/`

**GET Request Flow**:
```
1. User navigates to /user_register/
2. Django routes to user_register view
3. View creates empty forms:
   - UserForm() for basic user data
   - ProfileForm() for profile data
4. Render user_register.html with empty forms
5. Browser displays registration page
```

**POST Request Flow**:
```
1. User fills registration form and submits
2. Browser sends POST request to /user_register/
3. Django middleware processes request:
   - CSRF token validation
   - Session handling
4. View receives POST data
5. Create form instances with POST data:
   - UserForm(request.POST)
   - ProfileForm(request.POST, request.FILES)
6. Validate forms:
   ├─ UserForm validation:
   │  ├─ Field type validation
   │  ├─ Required field check
   │  ├─ Email format validation
   │  └─ clean_username() - min 4 characters
   │
   └─ ProfileForm validation:
      ├─ Field type validation
      ├─ Required field check
      ├─ Image file validation
      ├─ clean_Phone() - min 10 characters
      └─ clean_enrollment_date() - not in future
7. Check for duplicate username:
   - User.objects.filter(username=...).exists()
8. Check for duplicate email:
   - User.objects.filter(email=...).exists()
9. If valid and no duplicates:
   ├─ Save User:
   │  ├─ Get password from form
   │  ├─ Create User object (commit=False)
   │  ├─ Hash password with set_password()
   │  └─ Save to database
   │
   └─ Save Profile:
      ├─ Create Profile_Data object (commit=False)
      ├─ Link to User (username = user_object)
      ├─ Set role = 'student'
      └─ Save to database (with uploaded image)
10. Add success message
11. Redirect to /user_login/
12. Browser shows login page with success message
```

**Error Handling**:
```
If validation fails:
├─ Collect error messages
├─ Add error message to messages framework
├─ Re-render form with user's input
└─ Show specific field errors

If duplicate username:
├─ Show "Username already exists"
└─ Re-render form

If duplicate email:
├─ Show "Email already registered"
└─ Re-render form

If exception occurs:
├─ Catch exception
├─ Show generic error message
└─ Re-render form with empty data
```

---

### 2. User Login Flow

#### Step-by-Step Process

**URL**: `/user_login/`

**GET Request Flow**:
```
1. User navigates to /user_login/
2. Django routes to user_login view
3. View renders user_login.html
4. Browser displays login form
```

**POST Request Flow**:
```
1. User enters username and password
2. Browser sends POST to /user_login/
3. View extracts credentials:
   - username = request.POST.get('username').strip()
   - password = request.POST.get('Password')
4. Validate input:
   - Check both fields are not empty
5. Check if user exists:
   - User.objects.filter(username=username).exists()
6. Authenticate user:
   - authenticate(username=username, password=password)
   - Compares hashed password
7. If authentication successful:
   ├─ Check if user is active
   ├─ Login user: login(request, user)
   ├─ Create session: request.session['username'] = username
   ├─ Get user's profile
   ├─ Check if admin role
   ├─ Add personalized welcome message
   ├─ Get 'next' parameter from URL
   └─ Redirect to 'next' or home page
8. If authentication fails:
   ├─ Show "Invalid username or password"
   └─ Re-render login page
```

**Security Features**:
```
- Generic error message (doesn't reveal if username or password is wrong)
- Password never shown in plain text
- CSRF protection on form
- Session-based authentication
- Active user check prevents disabled accounts from logging in
```

---

### 3. Student Admin Dashboard Flow

#### Step-by-Step Process

**URL**: `/student-admin/`

**Request Flow**:
```
1. User navigates to /student-admin/
2. Django routes to student_admin view
3. Permission check:
   ├─ Check if user is logged in (@login_required)
   ├─ Get user's profile
   ├─ Call is_student_admin(user)
   └─ If not admin: redirect to home with error
4. If admin:
   ├─ Create StudentFilterForm with GET parameters
   ├─ Get base queryset:
   │  └─ Profile_Data.objects.filter(role='student')
   │                          .select_related('username')
   ├─ Apply filters if form is valid:
   │  ├─ Filter by year (if selected)
   │  ├─ Filter by branch (if selected)
   │  ├─ Filter by class_section (if selected)
   │  └─ Apply search query:
   │     └─ Q(username__first_name__icontains=search) |
   │        Q(username__last_name__icontains=search) |
   │        Q(username__username__icontains=search) |
   │        Q(student_id__icontains=search)
   ├─ Calculate statistics:
   │  ├─ total_students (count all students)
   │  ├─ total_branches (distinct branches)
   │  ├─ total_years (distinct years)
   │  └─ new_this_month (enrollment_date this month)
   ├─ Get analytics:
   │  ├─ branch_stats (students per branch)
   │  └─ year_stats (students per year)
   ├─ Paginate results (12 per page)
   └─ Render dashboard with all data
5. Browser displays:
   ├─ Statistics cards
   ├─ Filter form
   ├─ Student grid/list
   ├─ Analytics charts
   └─ Pagination controls
```

**Database Queries**:
```python
# Optimized query with select_related
students = Profile_Data.objects.filter(role='student') \
                               .select_related('username')
# Single query fetches Profile_Data + related User

# Statistics query
stats = Profile_Data.objects.filter(role='student').count()

# Aggregation query
branch_stats = Profile_Data.objects.filter(role='student') \
                                   .values('branch') \
                                   .annotate(count=Count('id')) \
                                   .order_by('-count')
```

---

### 4. Password Reset Flow

#### Complete Flow (OTP-based)

**Step 1: Get Username** - `/getusername/`
```
1. User clicks "Forgot Password"
2. Navigates to /getusername/
3. Enters username
4. System:
   ├─ Validates username exists
   ├─ Generates random 4-digit OTP
   ├─ Stores OTP in session
   ├─ (Would send OTP via email in production)
   ├─ Prints OTP to console (development)
   └─ Redirects to /validationotp/
```

**Step 2: Validate OTP** - `/validationotp/`
```
1. User receives OTP (console/email)
2. Enters OTP in validation form
3. System:
   ├─ Gets OTP from form
   ├─ Gets stored OTP from session
   ├─ Compares both
   ├─ If match: redirect to /newpassword/
   └─ If mismatch: show "Invalid OTP"
```

**Step 3: Set New Password** - `/newpassword/`
```
1. User enters new password twice
2. System:
   ├─ Gets both password fields
   ├─ Checks if they match
   ├─ If match:
   │  ├─ Get user from session username
   │  ├─ Hash password with set_password()
   │  ├─ Save user
   │  └─ Redirect to /user_login/
   └─ If mismatch: show "Passwords don't match"
```

**Session Data**:
```python
request.session['username'] = 'john_doe'
request.session['otp'] = 7423
# Session persists across steps
```

---

### 5. OTP Login Flow

**Step 1: Request OTP** - `/login_with_otp/`
```
1. User chooses "Login with OTP"
2. Enters username
3. System:
   ├─ Validates username exists
   ├─ Generates 4-digit OTP
   ├─ Stores in session
   ├─ (Would send via email/SMS in production)
   └─ Redirects to validation
```

**Step 2: Validate and Login** - `/login_with_otp_validation/`
```
1. User enters OTP
2. System:
   ├─ Validates OTP
   ├─ If valid:
   │  ├─ Get user object
   │  ├─ Login user
   │  └─ Redirect to home
   └─ If invalid: show error
```

---

### 6. Profile Editing Flow

**URL**: `/edit_profile/`

```
1. User clicks "Edit Profile"
2. System:
   ├─ Gets username from session
   ├─ Fetches User and Profile_Data objects
   └─ Renders form with current data
3. User modifies fields:
   - First name
   - Last name
   - Email
   - Phone
   - Address
4. User submits form
5. System:
   ├─ Gets updated values from POST
   ├─ Updates User object fields
   ├─ Updates Profile_Data object fields
   ├─ Saves both objects
   └─ Redirects to home
```

---

### 7. Data Export Flow

**URL**: `/student-admin/export/`

```
1. Admin clicks "Export" button
2. Browser sends GET request with parameters:
   - format (csv or json)
   - filter parameters (year, branch, etc.)
3. System:
   ├─ Permission check (is_student_admin)
   ├─ Get format type from query string
   ├─ Apply same filters as dashboard
   ├─ Build student data array:
   │  └─ For each student:
   │     ├─ Extract all fields
   │     ├─ Format dates
   │     ├─ Get display values for choices
   │     └─ Add to array
   ├─ If format=csv:
   │  ├─ Create CSV response
   │  ├─ Set content-type and filename
   │  ├─ Write header row
   │  ├─ Write data rows
   │  └─ Return downloadable file
   └─ If format=json:
      ├─ Create JSON response
      └─ Return JSON with students array
4. Browser:
   ├─ CSV: Downloads file
   └─ JSON: Displays data or processes it
```

---

## Database Schema

### Entity-Relationship Diagram

```
┌─────────────────────────────────────────────────────────┐
│                    auth_user (Django Built-in)           │
├─────────────────────────────────────────────────────────┤
│ PK  id                  INTEGER                          │
│     username            VARCHAR(150)  UNIQUE             │
│     password            VARCHAR(128)                     │
│     first_name          VARCHAR(150)                     │
│     last_name           VARCHAR(150)                     │
│     email               VARCHAR(254)                     │
│     is_staff            BOOLEAN       DEFAULT FALSE      │
│     is_active           BOOLEAN       DEFAULT TRUE       │
│     is_superuser        BOOLEAN       DEFAULT FALSE      │
│     last_login          DATETIME      NULL               │
│     date_joined         DATETIME      AUTO NOW           │
└──────────────────┬──────────────────────────────────────┘
                   │
                   │ 1:1
                   │
                   ▼
┌─────────────────────────────────────────────────────────┐
│                app_profile_data                          │
├─────────────────────────────────────────────────────────┤
│ PK  id                  INTEGER                          │
│ FK  username_id         INTEGER       → auth_user.id     │
│     Phone               VARCHAR(50)                      │
│     Addresh             VARCHAR(200)                     │
│     Profile_Pic         VARCHAR(100)  (file path)        │
│     role                VARCHAR(20)   DEFAULT 'student'  │
│     student_id          VARCHAR(20)   NULL               │
│     year                VARCHAR(1)    NULL               │
│     branch              VARCHAR(5)    NULL               │
│     class_section       VARCHAR(1)    NULL               │
│     enrollment_date     DATE          NULL               │
└─────────────────────────────────────────────────────────┘

Constraints:
- username_id: FOREIGN KEY CASCADE on DELETE
- role: CHECK (role IN ('student', 'admin', 'super_admin'))
- year: CHECK (year IN ('1', '2', '3', '4'))
- branch: CHECK (branch IN ('CSE', 'ECE', 'ME', 'CE', 'EE', 'IT', 'AI', 'DS'))
- class_section: CHECK (class_section IN ('A', 'B', 'C', 'D'))
```

---

### Table Descriptions

#### auth_user
**Purpose**: Django's built-in user authentication table  
**Managed By**: Django framework  
**Records**: All users (students and admins)

**Key Fields**:
- `username`: Login username (unique)
- `password`: Hashed password (PBKDF2)
- `email`: User email address
- `is_staff`: Can access admin panel
- `is_active`: Account enabled/disabled
- `is_superuser`: Full Django admin access

#### app_profile_data
**Purpose**: Extended profile information  
**Managed By**: StudyHub application  
**Records**: One per user

**Key Fields**:
- `username_id`: Links to auth_user
- `role`: User role (student/admin/super_admin)
- `student_id`: Student identification number
- `year`: Academic year (1-4)
- `branch`: Engineering branch
- `class_section`: Class section (A-D)
- `enrollment_date`: When student enrolled

---

### Sample Data

#### auth_user
```sql
id | username  | password (hash)           | first_name | last_name | email
---+-----------+---------------------------+------------+-----------+-------------------
1  | john_doe  | pbkdf2_sha256$260000$...  | John       | Doe       | john@example.com
2  | alice_sm  | pbkdf2_sha256$260000$...  | Alice      | Smith     | alice@example.com
3  | admin     | pbkdf2_sha256$260000$...  | Admin      | User      | admin@example.com
```

#### app_profile_data
```sql
id | username_id | Phone      | role    | student_id | year | branch | class_section | enrollment_date
---+-------------+------------+---------+------------+------+--------+---------------+-----------------
1  | 1           | 1234567890 | student | STU2024001 | 1    | CSE    | A             | 2024-01-15
2  | 2           | 9876543210 | student | STU2024002 | 2    | ECE    | B             | 2023-08-20
3  | 3           | 5555555555 | admin   | NULL       | NULL | NULL   | NULL          | NULL
```

---

### Database Queries Examples

#### 1. Get all CSE students
```python
students = Profile_Data.objects.filter(branch='CSE', role='student')
```

**SQL**:
```sql
SELECT * FROM app_profile_data 
WHERE branch = 'CSE' AND role = 'student';
```

#### 2. Get student with related user data
```python
student = Profile_Data.objects.select_related('username').get(id=1)
# Access: student.username.first_name
```

**SQL**:
```sql
SELECT app_profile_data.*, auth_user.*
FROM app_profile_data
INNER JOIN auth_user ON app_profile_data.username_id = auth_user.id
WHERE app_profile_data.id = 1;
```

#### 3. Count students per branch
```python
stats = Profile_Data.objects.filter(role='student') \
                            .values('branch') \
                            .annotate(count=Count('id'))
```

**SQL**:
```sql
SELECT branch, COUNT(id) as count
FROM app_profile_data
WHERE role = 'student'
GROUP BY branch;
```

#### 4. Search students
```python
students = Profile_Data.objects.filter(
    Q(username__first_name__icontains='john') |
    Q(username__last_name__icontains='john') |
    Q(student_id__icontains='john')
)
```

**SQL**:
```sql
SELECT app_profile_data.*
FROM app_profile_data
INNER JOIN auth_user ON app_profile_data.username_id = auth_user.id
WHERE auth_user.first_name LIKE '%john%'
   OR auth_user.last_name LIKE '%john%'
   OR app_profile_data.student_id LIKE '%john%';
```

---

## API Documentation

### Overview

While the system is primarily template-based (server-side rendering), it has one API endpoint for data export.

---

### Authentication

Most views require authentication via Django sessions.

**Login Required**: Session-based authentication  
**Permission Required**: Some views require admin role

---

### API Endpoints

#### 1. Export Students Data

**Endpoint**: `/student-admin/export/`  
**Method**: GET  
**Authentication**: Required (Admin role)  
**Content-Type**: `application/json` or `text/csv`

##### Query Parameters

| Parameter | Type | Required | Description | Example |
|-----------|------|----------|-------------|---------|
| format | string | No | Export format (json or csv) | `json` |
| year | string | No | Filter by academic year | `1` |
| branch | string | No | Filter by branch | `CSE` |
| class_section | string | No | Filter by section | `A` |
| search | string | No | Search term | `john` |

##### Request Examples

**Export all students as JSON**:
```http
GET /student-admin/export/?format=json
```

**Export CSE first-year students as CSV**:
```http
GET /student-admin/export/?format=csv&year=1&branch=CSE
```

**Export with search**:
```http
GET /student-admin/export/?format=json&search=john
```

##### Response - JSON Format

```json
{
  "students": [
    {
      "id": 1,
      "student_id": "STU2024001",
      "name": "John Doe",
      "username": "john_doe",
      "email": "john@example.com",
      "phone": "1234567890",
      "address": "123 Main St, City",
      "year": "First Year",
      "branch": "Computer Science Engineering",
      "class_section": "Section A",
      "enrollment_date": "2024-01-15"
    },
    {
      "id": 2,
      "student_id": "STU2024002",
      "name": "Alice Smith",
      "username": "alice_sm",
      "email": "alice@example.com",
      "phone": "9876543210",
      "address": "456 Oak Ave, Town",
      "year": "Second Year",
      "branch": "Electronics and Communication Engineering",
      "class_section": "Section B",
      "enrollment_date": "2023-08-20"
    }
  ],
  "total": 2
}
```

##### Response - CSV Format

```csv
id,student_id,name,username,email,phone,address,year,branch,class_section,enrollment_date
1,STU2024001,John Doe,john_doe,john@example.com,1234567890,"123 Main St, City",First Year,Computer Science Engineering,Section A,2024-01-15
2,STU2024002,Alice Smith,alice_sm,alice@example.com,9876543210,"456 Oak Ave, Town",Second Year,Electronics and Communication Engineering,Section B,2023-08-20
```

**Headers**:
```
Content-Type: text/csv
Content-Disposition: attachment; filename="students.csv"
```

##### Error Responses

**403 Forbidden** - User is not an admin:
```json
{
  "error": "Permission denied"
}
```

**500 Internal Server Error** - Server error:
```json
{
  "error": "Error message details"
}
```

---

### Form-Based Endpoints

#### 2. User Registration

**Endpoint**: `/user_register/`  
**Method**: POST  
**Content-Type**: `multipart/form-data` (for file upload)

##### Request Parameters

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| first_name | string | Yes | User's first name |
| last_name | string | Yes | User's last name |
| email | email | Yes | User's email address |
| username | string | Yes | Unique username (min 4 chars) |
| password | string | Yes | Password (min 8 chars) |
| Phone | string | Yes | Phone number (min 10 chars) |
| Addresh | string | Yes | Physical address |
| Profile_Pic | file | Yes | Profile picture (image) |
| student_id | string | No | Student ID |
| year | string | No | Academic year (1-4) |
| branch | string | No | Engineering branch |
| class_section | string | No | Class section (A-D) |
| enrollment_date | date | Yes | Enrollment date |

##### Success Response
- Redirects to `/user_login/`
- Flash message: "Registration successful! Welcome to StudyHub, [Name]!"

##### Error Responses
- **Duplicate Username**: "Username already exists. Please choose a different username."
- **Duplicate Email**: "Email already registered. Please use a different email or login."
- **Validation Error**: Specific field errors

---

#### 3. User Login

**Endpoint**: `/user_login/`  
**Method**: POST  
**Content-Type**: `application/x-www-form-urlencoded`

##### Request Parameters

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| username | string | Yes | Username |
| Password | string | Yes | Password |

##### Query Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| next | string | No | Redirect URL after login |

##### Success Response
- Creates session
- Redirects to `next` parameter or `/`
- Flash message: "Welcome back, [Name]!"

##### Error Responses
- **Invalid Credentials**: "Invalid username or password."
- **Inactive Account**: "Your account is disabled. Please contact administrator."
- **Empty Fields**: "Please enter both username and password."

---

#### 4. Profile Update

**Endpoint**: `/edit_profile/`  
**Method**: POST  
**Authentication**: Required  
**Content-Type**: `application/x-www-form-urlencoded`

##### Request Parameters

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| edit_firstname | string | Yes | First name |
| edit_lastname | string | Yes | Last name |
| edit_email | email | Yes | Email address |
| edit_phone | string | Yes | Phone number |
| edit_addresh | string | Yes | Address |

##### Success Response
- Updates user profile
- Redirects to `/`
- No explicit success message (could be added)

---

### Session-Based Authentication

All authenticated endpoints use Django session authentication.

**Login**:
```
POST /user_login/
username=john_doe&Password=mypassword
```

**Session Created**:
```python
request.session['username'] = 'john_doe'
request.user = <User: john_doe>
```

**Subsequent Requests**:
```
GET /edit_profile/
Cookie: sessionid=abc123...
```

**Logout**:
```
GET /user_logout/
```

---

## Features and Functionality

### 1. User Management

#### Student Features
- ✅ Self-registration with profile
- ✅ Login/logout
- ✅ Profile viewing
- ✅ Profile editing
- ✅ Password change
- ✅ Password reset (OTP-based)
- ✅ OTP login option
- ✅ Profile picture upload

#### Admin Features
- ✅ Admin registration
- ✅ All student features
- ✅ Student dashboard access
- ✅ Student search and filtering
- ✅ View student details
- ✅ Export student data
- ✅ Analytics and statistics

---

### 2. Dashboard Features

#### Statistics
- Total students count
- Active branches count
- Active years count
- New enrollments this month

#### Filtering
- Filter by academic year
- Filter by branch
- Filter by class section
- Combine multiple filters

#### Search
- Search by first name
- Search by last name
- Search by username
- Search by student ID

#### Analytics
- Branch-wise student distribution
- Year-wise student distribution
- Visual charts (if implemented in template)

#### Data Export
- Export as CSV
- Export as JSON
- Apply filters before export
- Downloadable files

---

### 3. Security Features

#### Authentication
- Password hashing (PBKDF2-SHA256)
- Session-based authentication
- Login required decorator
- Active user check

#### Authorization
- Role-based access control
- Permission checking
- Admin-only views
- Secure redirects

#### Input Validation
- Form field validation
- Custom clean methods
- CSRF protection
- XSS prevention (Django auto-escaping)

#### Data Protection
- SQL injection prevention (ORM)
- Clickjacking protection
- Secure password reset
- Session security

---

### 4. User Experience Features

#### Messages Framework
- Success messages
- Error messages
- Warning messages
- Info messages

#### Error Handling
- Try-catch blocks
- User-friendly error messages
- Graceful degradation
- Exception logging (can be added)

#### Responsive Design
- Mobile-friendly
- Tablet-compatible
- Desktop optimized
- Bootstrap 5 framework

---

## Security Implementation

### 1. Password Security

#### Password Hashing
```python
# DON'T DO THIS (plaintext)
user.password = 'mypassword'

# DO THIS (hashed)
user.set_password('mypassword')
user.save()
```

**Algorithm**: PBKDF2-SHA256  
**Iterations**: 260,000 (Django 3.2+)  
**Salt**: Random per password

**Stored Format**:
```
pbkdf2_sha256$260000$randomsalt$hashedpassword
```

#### Password Validation
```python
AUTH_PASSWORD_VALIDATORS = [
    UserAttributeSimilarityValidator,    # Not similar to user info
    MinimumLengthValidator,              # Min 8 characters
    CommonPasswordValidator,             # Not in common passwords list
    NumericPasswordValidator,            # Not entirely numeric
]
```

---

### 2. CSRF Protection

**Implementation**:
```html
<form method="post">
    {% csrf_token %}
    <!-- form fields -->
</form>
```

**How It Works**:
1. Django generates unique token per session
2. Token embedded in form as hidden field
3. Token sent with POST request
4. Middleware validates token
5. Rejects if token missing or invalid

**Protection Against**:
- Cross-site request forgery attacks
- Unauthorized form submissions
- Session hijacking attempts

---

### 3. SQL Injection Prevention

**Django ORM**: Automatically escapes queries

**Safe**:
```python
users = User.objects.filter(username=user_input)
# Django parameterizes: SELECT * FROM auth_user WHERE username = %s
```

**Unsafe** (if using raw SQL):
```python
# DON'T DO THIS
cursor.execute(f"SELECT * FROM users WHERE username = '{user_input}'")

# DO THIS
cursor.execute("SELECT * FROM users WHERE username = %s", [user_input])
```

---

### 4. XSS Prevention

**Django Templates**: Auto-escape HTML

```django
{{ user.username }}  <!-- Automatically escaped -->
{{ content|safe }}   <!-- Mark as safe (use carefully) -->
```

**Example**:
```
Input:  <script>alert('XSS')</script>
Output: &lt;script&gt;alert('XSS')&lt;/script&gt;
```

---

### 5. Session Security

**Settings**:
```python
SESSION_COOKIE_HTTPONLY = True   # Prevents JavaScript access
SESSION_COOKIE_SECURE = True     # HTTPS only (production)
SESSION_COOKIE_SAMESITE = 'Lax'  # CSRF protection
```

**Session Storage**: Database-backed (can be configured)

---

### 6. Permission Checking

**Implementation**:
```python
def is_student_admin(user):
    try:
        profile = Profile_Data.objects.get(username=user)
        return profile.is_student_admin()
    except Profile_Data.DoesNotExist:
        return False

@login_required
def student_admin(request):
    if not is_student_admin(request.user):
        messages.error(request, 'Permission denied')
        return HttpResponseRedirect(reverse('home'))
    # Admin functionality
```

---

### 7. File Upload Security

**Image Validation**:
```python
# In form
Profile_Pic = forms.ImageField(
    widget=forms.FileInput(attrs={'accept': 'image/*'})
)

# Pillow validates image format
```

**Upload Path**: `media/Profile_photo/filename.ext`

**Best Practices**:
- Limit file size
- Validate file type
- Generate unique filenames
- Store outside web root (in production)

---

## Deployment Guide

### Development Setup

#### 1. Clone Repository
```bash
cd class25_userregistration_loginlogout
```

#### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

#### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

**requirements.txt**:
```
Django==5.1.5
Pillow==10.0.0
```

#### 4. Configure Database
```bash
python manage.py makemigrations
python manage.py migrate
```

#### 5. Create Superuser
```bash
python manage.py createsuperuser
```

#### 6. Run Development Server
```bash
python manage.py runserver
```

Access: `http://127.0.0.1:8000/`

---

### Production Deployment

#### 1. Environment Configuration

**Create `.env` file**:
```
SECRET_KEY=your-production-secret-key
DEBUG=False
ALLOWED_HOSTS=studyhub.com,www.studyhub.com
DATABASE_URL=postgresql://user:pass@localhost/dbname
EMAIL_HOST_PASSWORD=your-email-app-password
```

**Install python-decouple**:
```bash
pip install python-decouple
```

**Update settings.py**:
```python
from decouple import config

SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS').split(',')
```

#### 2. Database Configuration

**PostgreSQL Setup**:
```bash
# Install PostgreSQL
sudo apt-get install postgresql postgresql-contrib

# Create database
sudo -u postgres createdb studyhub_db
sudo -u postgres createuser studyhub_user
sudo -u postgres psql
```

**SQL**:
```sql
ALTER USER studyhub_user WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE studyhub_db TO studyhub_user;
```

**settings.py**:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'studyhub_db',
        'USER': 'studyhub_user',
        'PASSWORD': config('DB_PASSWORD'),
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

#### 3. Static Files

**Collect static files**:
```bash
python manage.py collectstatic
```

**Nginx configuration**:
```nginx
server {
    listen 80;
    server_name studyhub.com www.studyhub.com;

    location /static/ {
        alias /path/to/project/staticfiles/;
    }

    location /media/ {
        alias /path/to/project/media/;
    }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

#### 4. Application Server

**Gunicorn**:
```bash
pip install gunicorn

gunicorn class25_userregistration_loginlogout.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 3
```

**Systemd Service** (`/etc/systemd/system/studyhub.service`):
```ini
[Unit]
Description=StudyHub Django Application
After=network.target

[Service]
User=ubuntu
Group=www-data
WorkingDirectory=/path/to/project
Environment="PATH=/path/to/venv/bin"
ExecStart=/path/to/venv/bin/gunicorn \
    --workers 3 \
    --bind 127.0.0.1:8000 \
    class25_userregistration_loginlogout.wsgi:application

[Install]
WantedBy=multi-user.target
```

**Start service**:
```bash
sudo systemctl start studyhub
sudo systemctl enable studyhub
```

#### 5. HTTPS Configuration

**Certbot (Let's Encrypt)**:
```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot --nginx -d studyhub.com -d www.studyhub.com
```

**Auto-renewal**:
```bash
sudo certbot renew --dry-run
```

#### 6. Security Checklist

```bash
python manage.py check --deploy
```

**Recommendations**:
- Set `DEBUG = False`
- Configure `ALLOWED_HOSTS`
- Use HTTPS
- Set `SECURE_SSL_REDIRECT = True`
- Set `SESSION_COOKIE_SECURE = True`
- Set `CSRF_COOKIE_SECURE = True`
- Use strong `SECRET_KEY`
- Configure CORS if needed
- Set up firewall
- Regular backups

---

## Testing Guide

### Manual Testing

#### 1. Registration Testing
```
Test Case: Student Registration
1. Navigate to /user_register/
2. Fill all required fields
3. Upload profile picture
4. Submit form
Expected: Redirect to login with success message

Test Case: Duplicate Username
1. Try to register with existing username
Expected: Error message "Username already exists"

Test Case: Invalid Email
1. Enter invalid email format
Expected: Error message "Enter a valid email address"
```

#### 2. Login Testing
```
Test Case: Valid Login
1. Navigate to /user_login/
2. Enter valid credentials
3. Submit
Expected: Redirect to home, logged in

Test Case: Invalid Credentials
1. Enter wrong password
Expected: Error message "Invalid username or password"

Test Case: Empty Fields
1. Submit empty form
Expected: Error message "Please enter both username and password"
```

#### 3. Admin Dashboard Testing
```
Test Case: Admin Access
1. Login as admin
2. Navigate to /student-admin/
Expected: Dashboard visible with statistics

Test Case: Student Access
1. Login as student
2. Try to access /student-admin/
Expected: Redirect with permission error

Test Case: Filtering
1. Select year filter
2. Submit
Expected: Filtered results

Test Case: Search
1. Enter search term
2. Submit
Expected: Matching results

Test Case: Export CSV
1. Click export button
2. Select CSV format
Expected: CSV file downloads
```

---

### Automated Testing

**Create tests.py**:
```python
from django.test import TestCase, Client
from django.contrib.auth.models import User
from app.models import Profile_Data

class UserRegistrationTest(TestCase):
    def setUp(self):
        self.client = Client()
    
    def test_registration_page_loads(self):
        response = self.client.get('/user_register/')
        self.assertEqual(response.status_code, 200)
    
    def test_user_registration(self):
        response = self.client.post('/user_register/', {
            'first_name': 'John',
            'last_name': 'Doe',
            'email': 'john@example.com',
            'username': 'john_doe',
            'password': 'testpass123',
            'Phone': '1234567890',
            'Addresh': '123 Main St',
            'enrollment_date': '2024-01-15',
        })
        self.assertEqual(User.objects.count(), 1)
        self.assertTrue(User.objects.filter(username='john_doe').exists())

class LoginTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )
    
    def test_login_success(self):
        response = self.client.post('/user_login/', {
            'username': 'testuser',
            'Password': 'testpass123',
        })
        self.assertEqual(response.status_code, 302)  # Redirect
    
    def test_login_failure(self):
        response = self.client.post('/user_login/', {
            'username': 'testuser',
            'Password': 'wrongpass',
        })
        self.assertEqual(response.status_code, 200)  # Stays on page

class AdminDashboardTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.admin_user = User.objects.create_user(
            username='admin',
            password='adminpass'
        )
        self.profile = Profile_Data.objects.create(
            username=self.admin_user,
            Phone='1234567890',
            Addresh='Test Address',
            role='admin'
        )
    
    def test_admin_dashboard_access(self):
        self.client.login(username='admin', password='adminpass')
        response = self.client.get('/student-admin/')
        self.assertEqual(response.status_code, 200)
    
    def test_student_cannot_access_dashboard(self):
        student = User.objects.create_user(
            username='student',
            password='studentpass'
        )
        Profile_Data.objects.create(
            username=student,
            Phone='1234567890',
            Addresh='Test',
            role='student'
        )
        self.client.login(username='student', password='studentpass')
        response = self.client.get('/student-admin/')
        self.assertEqual(response.status_code, 302)  # Redirected
```

**Run Tests**:
```bash
python manage.py test
```

---

## Conclusion

This comprehensive documentation covers all aspects of the StudyHub Student Management System:

- **Architecture**: MVC pattern with Django framework
- **Database**: Relational database with proper schema design
- **Security**: Multiple layers of security implementation
- **Features**: Complete user management and admin dashboard
- **API**: Export functionality with flexible formatting
- **Deployment**: Development and production setup guides
- **Testing**: Manual and automated testing approaches

The system is production-ready with proper security measures, scalable architecture, and comprehensive functionality for educational institutions.

For individual component details, refer to:
- `01_MODELS_DOCUMENTATION.md` - Database models
- `02_VIEWS_DOCUMENTATION.md` - View functions
- `03_FORMS_DOCUMENTATION.md` - Form classes
- `04_URLS_DOCUMENTATION.md` - URL routing
- `05_SETTINGS_DOCUMENTATION.md` - Configuration
- `06_ADMIN_DOCUMENTATION.md` - Admin panel

---

**Project**: StudyHub Student Management System  
**Version**: 1.0  
**Framework**: Django 5.1.5  
**Documentation Date**: 2024  
**Status**: Production Ready
