# URLs Documentation

## Overview
This documentation covers URL routing for the StudyHub Student Management System across two files:
1. **Project-level URLs** (`class25_userregistration_loginlogout/urls.py`)
2. **App-level URLs** (`app/urls.py`)

---

## 1. Project-Level URLs
**File**: `class25_userregistration_loginlogout/urls.py`

### Code
```python
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app.urls'))
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

---

### URL Patterns

#### 1. Admin Panel
```python
path('admin/', admin.site.urls)
```

**URL**: `http://127.0.0.1:8000/admin/`  
**Purpose**: Django's built-in admin panel  
**Access**: Requires superuser account  
**Features**:
- User management
- Profile_Data management
- Database inspection
- Model CRUD operations

**Creating Superuser**:
```bash
python manage.py createsuperuser
```

---

#### 2. App URLs (Include)
```python
path('', include('app.urls'))
```

**URL**: `http://127.0.0.1:8000/`  
**Purpose**: Includes all URLs from `app/urls.py`  
**Explanation**:
- Empty string `''` means root URL
- `include('app.urls')` imports all patterns from app/urls.py
- All app URLs are accessible from the root domain

**URL Inheritance**:
```
Project:  path('', include('app.urls'))
App:      path('user_login/', user_login, name="user_login")
Result:   http://127.0.0.1:8000/user_login/
```

---

#### 3. Media Files Configuration
```python
+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

**Purpose**: Serves uploaded media files during development  
**Settings Used**:
- `MEDIA_URL = 'media/'` (URL prefix)
- `MEDIA_ROOT = os.path.join(BASE_DIR, 'media')` (filesystem path)

**Example**:
```
File Location: media/Profile_photo/john.jpg
Access URL: http://127.0.0.1:8000/media/Profile_photo/john.jpg
```

**⚠️ Development Only**: This only works when `DEBUG = True`. For production, configure web server (Nginx/Apache) to serve media files.

---

### Complete Project URL Structure

```
http://127.0.0.1:8000/
├── admin/                          # Django admin panel
├── media/                          # Media files (images, uploads)
│   └── Profile_photo/              # Profile pictures
└── (app URLs - see below)          # All app-level URLs
```

---

## 2. App-Level URLs
**File**: `app/urls.py`

### Code
```python
from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name="home"),
    path('user_register/', user_register, name="user_register"),
    path('user_login/', user_login, name="user_login"),
    path('user_logout/', user_logout, name="user_logout"),

    path('Change_password/', Change_password, name="Change_password"),
    # forget password
    path('getusername/', getusername, name="getusername"),
    path('validationotp/', validationotp, name="validationotp"),
    path('newpassword/', newpassword, name="newpassword"),

    # login with otp
    path('login_with_otp/', login_with_otp, name="login_with_otp"),
    path('login_with_otp_validation/', login_with_otp_validation, name="login_with_otp_validation"),
    path('edit_profile/', edit_profile, name="edit_profile"),
    
    # Student Admin URLs
    path('student-admin/', student_admin, name="student_admin"),
    path('student-admin/student/<int:student_id>/', student_detail, name="student_detail"),
    path('student-admin/export/', export_students, name="export_students"),
    
    # College Admin URLs
    path('collegeadmin_register/', collegeadmin_register, name="collegeadmin_register"),
    path('collegeadmin_home/', collegeadmin_home, name="collegeadmin_home"),
]
```

---

## URL Patterns Reference

### Core URLs

| URL Pattern | View Function | Name | Methods | Auth Required |
|-------------|--------------|------|---------|---------------|
| `/` | `home` | `home` | GET | No |
| `/user_register/` | `user_register` | `user_register` | GET, POST | No |
| `/user_login/` | `user_login` | `user_login` | GET, POST | No |
| `/user_logout/` | `user_logout` | `user_logout` | GET | Yes |

---

### Password Management URLs

| URL Pattern | View Function | Name | Purpose |
|-------------|--------------|------|---------|
| `/Change_password/` | `Change_password` | `Change_password` | Change password while logged in |
| `/getusername/` | `getusername` | `getusername` | Enter username for password reset |
| `/validationotp/` | `validationotp` | `validationotp` | Validate OTP for password reset |
| `/newpassword/` | `newpassword` | `newpassword` | Set new password after OTP validation |

---

### OTP Login URLs

| URL Pattern | View Function | Name | Purpose |
|-------------|--------------|------|---------|
| `/login_with_otp/` | `login_with_otp` | `login_with_otp` | Request OTP for login |
| `/login_with_otp_validation/` | `login_with_otp_validation` | `login_with_otp_validation` | Validate OTP and login |

---

### Profile Management URLs

| URL Pattern | View Function | Name | Purpose |
|-------------|--------------|------|---------|
| `/edit_profile/` | `edit_profile` | `edit_profile` | Edit user profile information |

---

### Student Admin URLs

| URL Pattern | View Function | Name | Purpose | Parameters |
|-------------|--------------|------|---------|------------|
| `/student-admin/` | `student_admin` | `student_admin` | Student management dashboard | None |
| `/student-admin/student/<int:student_id>/` | `student_detail` | `student_detail` | Individual student details | `student_id` (int) |
| `/student-admin/export/` | `export_students` | `export_students` | Export student data | Query params |

---

### College Admin URLs

| URL Pattern | View Function | Name | Purpose |
|-------------|--------------|------|---------|
| `/collegeadmin_register/` | `collegeadmin_register` | `collegeadmin_register` | Admin registration |
| `/collegeadmin_home/` | `collegeadmin_home` | `collegeadmin_home` | Admin dashboard |

---

## URL Pattern Details

### 1. Home Page
```python
path('', home, name="home")
```

**Full URL**: `http://127.0.0.1:8000/`  
**View**: `home`  
**Name**: `home`  
**Purpose**: Landing page, shows user info if logged in

**Reverse URL**:
```python
from django.urls import reverse
url = reverse('home')  # Returns: '/'
```

---

### 2. User Registration
```python
path('user_register/', user_register, name="user_register")
```

**Full URL**: `http://127.0.0.1:8000/user_register/`  
**View**: `user_register`  
**Methods**: GET (show form), POST (process registration)  
**Template**: `user_register.html`

**Usage in Template**:
```html
<a href="{% url 'user_register' %}">Register</a>
```

---

### 3. User Login
```python
path('user_login/', user_login, name="user_login")
```

**Full URL**: `http://127.0.0.1:8000/user_login/`  
**View**: `user_login`  
**Methods**: GET, POST  
**Supports**: Next parameter for redirect after login

**Next Parameter Example**:
```
http://127.0.0.1:8000/user_login/?next=/edit_profile/
```

After login, redirects to `/edit_profile/`

---

### 4. User Logout
```python
path('user_logout/', user_logout, name="user_logout")
```

**Full URL**: `http://127.0.0.1:8000/user_logout/`  
**View**: `user_logout`  
**Auth**: Required (`@login_required` decorator)  
**Redirect**: Always to home page

---

### 5. Change Password
```python
path('Change_password/', Change_password, name="Change_password")
```

**Full URL**: `http://127.0.0.1:8000/Change_password/`  
**Auth**: Session-based (must be logged in)  
**Purpose**: Allow users to change their password

---

### 6. Password Reset Flow

#### Step 1: Get Username
```python
path('getusername/', getusername, name="getusername")
```
**URL**: `/getusername/`  
**Purpose**: User enters username to start password reset

#### Step 2: Validate OTP
```python
path('validationotp/', validationotp, name="validationotp")
```
**URL**: `/validationotp/`  
**Purpose**: User enters OTP received

#### Step 3: Set New Password
```python
path('newpassword/', newpassword, name="newpassword")
```
**URL**: `/newpassword/`  
**Purpose**: User sets new password

**Complete Flow**:
```
/getusername/ → /validationotp/ → /newpassword/ → /user_login/
```

---

### 7. OTP Login Flow

#### Step 1: Request OTP
```python
path('login_with_otp/', login_with_otp, name="login_with_otp")
```
**URL**: `/login_with_otp/`

#### Step 2: Validate OTP
```python
path('login_with_otp_validation/', login_with_otp_validation, name="login_with_otp_validation")
```
**URL**: `/login_with_otp_validation/`

**Complete Flow**:
```
/login_with_otp/ → /login_with_otp_validation/ → /home/
```

---

### 8. Edit Profile
```python
path('edit_profile/', edit_profile, name="edit_profile")
```

**Full URL**: `http://127.0.0.1:8000/edit_profile/`  
**Methods**: GET (show form), POST (save changes)  
**Auth**: Session-based

---

### 9. Student Admin Dashboard
```python
path('student-admin/', student_admin, name="student_admin")
```

**Full URL**: `http://127.0.0.1:8000/student-admin/`  
**Auth**: Login + Admin role required  
**Features**: Filtering, search, pagination, statistics

**Query Parameters**:
```
/student-admin/?year=1&branch=CSE&search=john&page=2
```

---

### 10. Student Detail Page
```python
path('student-admin/student/<int:student_id>/', student_detail, name="student_detail")
```

**URL Pattern**: `/student-admin/student/<int:student_id>/`  
**Parameter**: `student_id` (integer)  
**Auth**: Login + Admin role

**Examples**:
```
/student-admin/student/1/     # Student with ID 1
/student-admin/student/42/    # Student with ID 42
```

**Reverse URL**:
```python
url = reverse('student_detail', args=[student_id])
# Or
url = reverse('student_detail', kwargs={'student_id': 5})
```

**In Template**:
```html
<a href="{% url 'student_detail' student.id %}">View Details</a>
```

---

### 11. Export Students
```python
path('student-admin/export/', export_students, name="export_students")
```

**Full URL**: `http://127.0.0.1:8000/student-admin/export/`  
**Auth**: Login + Admin role  
**Method**: GET with query parameters

**Query Parameters**:
```
/student-admin/export/?format=csv&year=1&branch=CSE
/student-admin/export/?format=json
```

**Formats**:
- `format=csv`: Downloads CSV file
- `format=json`: Returns JSON response (default)

---

### 12. College Admin Registration
```python
path('collegeadmin_register/', collegeadmin_register, name="collegeadmin_register")
```

**Full URL**: `http://127.0.0.1:8000/collegeadmin_register/`  
**Purpose**: Register new admin users  
**Methods**: GET, POST

---

### 13. College Admin Home
```python
path('collegeadmin_home/', collegeadmin_home, name="collegeadmin_home")
```

**Full URL**: `http://127.0.0.1:8000/collegeadmin_home/`  
**Purpose**: Admin dashboard (similar to student_admin)

---

## URL Naming Convention

### Pattern
```python
path('url-pattern/', view_function, name="url_name")
```

**Benefits of Named URLs**:
1. **Reverse URL Resolution**: Get URL from name
2. **Template Usage**: `{% url 'name' %}`
3. **View Redirects**: `reverse('name')`
4. **Maintainability**: Change URL pattern without changing code

---

### Using Named URLs

#### In Views (Python)
```python
from django.urls import reverse
from django.http import HttpResponseRedirect

# Simple redirect
return HttpResponseRedirect(reverse('home'))

# With parameters
return HttpResponseRedirect(reverse('student_detail', args=[student_id]))
```

#### In Templates (HTML)
```html
<!-- Simple URL -->
<a href="{% url 'home' %}">Home</a>

<!-- With parameters -->
<a href="{% url 'student_detail' student.id %}">Details</a>

<!-- With query parameters -->
<form action="{% url 'student_admin' %}" method="get">
```

---

## URL Parameters

### Path Converters

#### int Converter
```python
path('student-admin/student/<int:student_id>/', student_detail, name="student_detail")
```

**Explanation**:
- `<int:student_id>`: Captures integer from URL
- `int`: Ensures value is an integer
- `student_id`: Parameter name passed to view

**View Function**:
```python
def student_detail(request, student_id):
    # student_id is available as integer
    student = Profile_Data.objects.get(id=student_id)
```

---

### Available Path Converters

| Converter | Matches | Example |
|-----------|---------|---------|
| `str` | Any non-empty string (default) | `<str:username>` |
| `int` | Zero or positive integers | `<int:student_id>` |
| `slug` | Slug strings (letters, numbers, hyphens, underscores) | `<slug:article>` |
| `uuid` | UUID strings | `<uuid:id>` |
| `path` | Any string, including slashes | `<path:file_path>` |

---

## Query Parameters

### Usage
Query parameters are passed after `?` in URL:
```
/student-admin/?year=1&branch=CSE&page=2
```

### Accessing in Views
```python
def student_admin(request):
    year = request.GET.get('year')        # '1'
    branch = request.GET.get('branch')    # 'CSE'
    page = request.GET.get('page')        # '2'
```

### With Forms
```python
filter_form = StudentFilterForm(request.GET or None)
```

---

## URL Organization

### By Feature

#### Authentication & User Management
```
/                           # Home
/user_register/             # Registration
/user_login/                # Login
/user_logout/               # Logout
/edit_profile/              # Profile editing
```

#### Password Management
```
/Change_password/           # Change password (logged in)
/getusername/               # Password reset step 1
/validationotp/             # Password reset step 2
/newpassword/               # Password reset step 3
```

#### OTP Login
```
/login_with_otp/            # OTP login step 1
/login_with_otp_validation/ # OTP login step 2
```

#### Student Administration
```
/student-admin/                         # Dashboard
/student-admin/student/<id>/            # Student details
/student-admin/export/                  # Export data
```

#### College Administration
```
/collegeadmin_register/     # Admin registration
/collegeadmin_home/         # Admin dashboard
```

---

## URL Best Practices

### 1. Consistent Naming
- Use underscores for multi-word URLs: `user_register`, `edit_profile`
- Use hyphens for admin URLs: `student-admin`

### 2. RESTful Patterns
```python
# Good - RESTful
/student-admin/student/<id>/         # Detail view

# Not used, but could be:
/students/                           # List
/students/<id>/                      # Detail
/students/<id>/edit/                 # Edit
```

### 3. Logical Grouping
Group related URLs together:
```python
# Student Admin URLs
path('student-admin/', ...)
path('student-admin/student/<int:student_id>/', ...)
path('student-admin/export/', ...)
```

### 4. Named URLs
Always provide names for reverse URL resolution:
```python
path('user_login/', user_login, name="user_login")
```

---

## URL Security Considerations

### 1. Login Protection
Some URLs should require authentication:
```python
@login_required
def user_logout(request):
    ...
```

### 2. Permission Checks
Admin URLs should check user role:
```python
def student_admin(request):
    if not is_student_admin(request.user):
        return HttpResponseRedirect(reverse('home'))
```

### 3. CSRF Protection
POST requests automatically protected by CSRF middleware

### 4. SQL Injection Prevention
Using `<int:student_id>` prevents SQL injection by ensuring integer type

---

## Common URL Patterns

### Redirect After Action
```python
# After login
return HttpResponseRedirect(reverse('home'))

# After registration
return HttpResponseRedirect(reverse('user_login'))

# After logout
return HttpResponseRedirect(reverse('home'))
```

### Next Parameter
```python
# In login view
next_page = request.GET.get('next', reverse('home'))
return HttpResponseRedirect(next_page)
```

**Usage**:
```html
<a href="{% url 'user_login' %}?next={% url 'edit_profile' %}">Login to Edit Profile</a>
```

---

## Testing URLs

### From Shell
```python
python manage.py shell

from django.urls import reverse

# Test URL generation
reverse('home')                           # '/'
reverse('student_detail', args=[5])       # '/student-admin/student/5/'
reverse('student_detail', kwargs={'student_id': 5})  # '/student-admin/student/5/'
```

### From Browser
```
http://127.0.0.1:8000/
http://127.0.0.1:8000/user_login/
http://127.0.0.1:8000/student-admin/
http://127.0.0.1:8000/student-admin/student/1/
```

---

## URL Resolution Process

1. **Request**: Browser sends request to `/user_login/`
2. **URL Matching**: Django checks `urlpatterns` from top to bottom
3. **View Execution**: Matching pattern calls `user_login` view
4. **Response**: View returns HttpResponse

### Example
```
Request: GET /student-admin/student/5/

Django checks:
  path('', home, name="home")                                         ❌ No match
  path('user_register/', ...)                                         ❌ No match
  ...
  path('student-admin/student/<int:student_id>/', student_detail)    ✅ Match!
  
Calls: student_detail(request, student_id=5)
```

---

## Complete URL Map

```
Project Root: http://127.0.0.1:8000/

Core:
├── /                                          → home
├── /user_register/                            → user_register
├── /user_login/                               → user_login
└── /user_logout/                              → user_logout

Password:
├── /Change_password/                          → Change_password
├── /getusername/                              → getusername
├── /validationotp/                            → validationotp
└── /newpassword/                              → newpassword

OTP Login:
├── /login_with_otp/                           → login_with_otp
└── /login_with_otp_validation/                → login_with_otp_validation

Profile:
└── /edit_profile/                             → edit_profile

Student Admin:
├── /student-admin/                            → student_admin
├── /student-admin/student/<int:student_id>/   → student_detail
└── /student-admin/export/                     → export_students

College Admin:
├── /collegeadmin_register/                    → collegeadmin_register
└── /collegeadmin_home/                        → collegeadmin_home

System:
├── /admin/                                    → Django Admin
└── /media/                                    → Media Files
```

---

## Related Files
- **views.py**: Contains view functions referenced in URL patterns
- **settings.py**: Configures `MEDIA_URL` and `MEDIA_ROOT`
- **templates/**: HTML files rendered by views
