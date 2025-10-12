# Views Documentation - app/views.py

## Overview
This file contains all the view functions for the StudyHub Student Management System. Views handle HTTP requests, process data, interact with models, and render templates.

---

## Dependencies
```python
from django.shortcuts import render, get_object_or_404
from .forms import *
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.core.mail import send_mail
from django.contrib.auth import login, logout, authenticate
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Count
from django.utils import timezone
import random
import json
```

---

## View Categories

The views are organized into the following categories:

1. **Core Views**: home, user_register, user_login, user_logout
2. **Password Management**: Change_password, getusername, validationotp, newpassword
3. **OTP Login**: login_with_otp, login_with_otp_validation
4. **Profile Management**: edit_profile
5. **Student Admin**: student_admin, student_detail, export_students
6. **College Admin**: collegeadmin_register, collegeadmin_home

---

## 1. Core Views

### 1.1 home(request)

**URL**: `/` (root)  
**Name**: `home`  
**Method**: GET  
**Authentication**: Not required

#### Purpose
Displays the home page with user information if logged in.

#### Code Flow
```python
def home(request):
    try:
        un = request.session.get('username')
        if un:
            try:
                UO = User.objects.get(username=un)
                PO = Profile_Data.objects.get(username=UO)
                d = {'UO': UO, 'PO': PO}
                return render(request, 'home.html', d)
            except (User.DoesNotExist, Profile_Data.DoesNotExist):
                request.session.flush()
                messages.warning(request, 'Your session has expired. Please login again.')
                return render(request, 'home.html')
        return render(request, 'home.html')
    except Exception as e:
        messages.error(request, 'An unexpected error occurred. Please try again.')
        return render(request, 'home.html')
```

#### Process
1. Retrieves username from session
2. If username exists:
   - Fetches User object
   - Fetches Profile_Data object
   - Passes both to template
3. If user/profile not found:
   - Clears session
   - Shows warning message
4. Handles exceptions gracefully

#### Context Variables
- `UO`: User object (Django User model)
- `PO`: Profile object (Profile_Data model)

#### Error Handling
- Catches `User.DoesNotExist` and `Profile_Data.DoesNotExist`
- Clears invalid session data
- Shows user-friendly error messages

---

### 1.2 user_register(request)

**URL**: `/user_register/`  
**Name**: `user_register`  
**Methods**: GET, POST  
**Authentication**: Not required

#### Purpose
Handles new student registration with profile creation.

#### Code Flow

##### GET Request
```python
EUFO = UserForm()
EPFO = ProfileForm()
d = {'EUFO': EUFO, 'EPFO': EPFO}
return render(request, 'user_register.html', d)
```

##### POST Request
1. **Validate Forms**
   ```python
   UFDO = UserForm(request.POST)
   PFDO = ProfileForm(request.POST, request.FILES)
   
   if UFDO.is_valid() and PFDO.is_valid():
   ```

2. **Check Duplicates**
   ```python
   if User.objects.filter(username=UFDO.cleaned_data.get('username')).exists():
       messages.error(request, 'Username already exists...')
       return render(request, 'user_register.html', d)
   
   if User.objects.filter(email=UFDO.cleaned_data.get('email')).exists():
       messages.error(request, 'Email already registered...')
       return render(request, 'user_register.html', d)
   ```

3. **Save User**
   ```python
   pw = UFDO.cleaned_data.get('password')
   MUFDO = UFDO.save(commit=False)
   MUFDO.set_password(pw)  # Hash password
   MUFDO.save()
   ```

4. **Save Profile**
   ```python
   MPFDO = PFDO.save(commit=False)
   MPFDO.username = MUFDO
   MPFDO.role = 'student'
   MPFDO.save()
   ```

5. **Send Welcome Email** (Optional)
   ```python
   message = f"Hello {MUFDO.first_name}!..."
   email = UFDO.cleaned_data.get('email')
   # Email sending code (commented for development)
   ```

6. **Success Response**
   ```python
   messages.success(request, f'Registration successful! Welcome to StudyHub, {MUFDO.first_name}!')
   return HttpResponseRedirect(reverse('user_login'))
   ```

#### Features
- ✅ Duplicate username detection
- ✅ Duplicate email detection
- ✅ Password hashing with `set_password()`
- ✅ Image upload handling
- ✅ Welcome email preparation
- ✅ Detailed validation error messages
- ✅ Comprehensive error handling

#### Error Scenarios
1. **Invalid form data**: Shows field-specific errors
2. **Duplicate username**: Returns error message
3. **Duplicate email**: Returns error message
4. **Database error**: Catches exception and shows generic error

---

### 1.3 user_login(request)

**URL**: `/user_login/`  
**Name**: `user_login`  
**Methods**: GET, POST  
**Authentication**: Not required

#### Purpose
Handles user authentication and login.

#### Code Flow

##### POST Request
1. **Get Credentials**
   ```python
   Un = request.POST.get('username', '').strip()
   Pw = request.POST.get('Password', '')
   ```

2. **Validate Input**
   ```python
   if not Un or not Pw:
       messages.error(request, 'Please enter both username and password.')
       return render(request, 'user_login.html')
   ```

3. **Check User Exists**
   ```python
   user_exists = User.objects.filter(username=Un).exists()
   if not user_exists:
       messages.error(request, 'Invalid username or password.')
       return render(request, 'user_login.html')
   ```

4. **Authenticate**
   ```python
   AUO = authenticate(username=Un, password=Pw)
   if AUO:
       if AUO.is_active:
   ```

5. **Login User**
   ```python
   login(request, AUO)
   request.session['username'] = Un
   ```

6. **Check Profile & Role**
   ```python
   profile = Profile_Data.objects.get(username=AUO)
   if profile.is_student_admin():
       messages.success(request, f'Welcome back, {AUO.first_name}! You have admin privileges.')
   ```

7. **Redirect**
   ```python
   next_page = request.GET.get('next', reverse('home'))
   return HttpResponseRedirect(next_page)
   ```

#### Features
- ✅ Input validation (empty fields)
- ✅ User existence check
- ✅ Password authentication
- ✅ Active user check
- ✅ Session creation
- ✅ Role-based welcome messages
- ✅ Next page redirection support
- ✅ Security: No information leak about invalid username vs password

#### Security Features
1. Generic error messages (doesn't reveal if username or password is wrong)
2. Checks if account is active
3. Uses Django's built-in `authenticate()` function
4. Supports redirect to protected pages after login

---

### 1.4 user_logout(request)

**URL**: `/user_logout/`  
**Name**: `user_logout`  
**Method**: GET  
**Authentication**: Required (`@login_required`)

#### Purpose
Logs out the current user and redirects to home page.

#### Code Flow
```python
@login_required
def user_logout(request):
    try:
        user_name = request.user.first_name or request.user.username
        logout(request)
        messages.info(request, f'Goodbye {user_name}! You have been logged out successfully.')
        return HttpResponseRedirect(reverse('home'))
    except Exception as e:
        logout(request)  # Force logout even if there's an error
        messages.error(request, 'Logout completed with some issues.')
        return HttpResponseRedirect(reverse('home'))
```

#### Features
- ✅ Stores user's name before logout
- ✅ Personalized goodbye message
- ✅ Forced logout on exceptions
- ✅ Always redirects to home

---

## 2. Password Management Views

### 2.1 Change_password(request)

**URL**: `/Change_password/`  
**Name**: `Change_password`  
**Methods**: GET, POST  
**Authentication**: Required (session-based)

#### Purpose
Allows logged-in users to change their password.

#### Code Flow
```python
def Change_password(request):
    un = request.session.get('username')
    Uo = User.objects.get(username=un)
    if request.method == "POST":
        pw = request.POST.get('Password')
        Uo.set_password(pw)
        Uo.save()
        return HttpResponseRedirect(reverse('home'))
    return render(request, 'Change_password.html')
```

#### Features
- Uses session to identify user
- Hashes password with `set_password()`
- Redirects to home after success

#### ⚠️ Security Issues
- No old password verification
- No password confirmation
- No validation for password strength
- User remains logged in after password change (should re-login)

---

### 2.2 getusername(request)

**URL**: `/getusername/`  
**Name**: `getusername`  
**Methods**: GET, POST  
**Authentication**: Not required

#### Purpose
First step of password reset - collects username and generates OTP.

#### Code Flow
```python
def getusername(request):
    if request.method == "POST":
        un = request.POST.get('username')
        UO = User.objects.get(username=un)
        if UO:
            otp = random.randint(1000, 9999)
            # send_mail() - commented
            print(otp)
            request.session['username'] = un
            request.session['otp'] = otp
            return HttpResponseRedirect(reverse('validationotp'))
        return HttpResponse('User Not Found')
    return render(request, 'getusername.html')
```

#### Process
1. User enters username
2. System verifies user exists
3. Generates 4-digit OTP (1000-9999)
4. Stores OTP and username in session
5. OTP printed to console (for development)
6. Redirects to OTP validation page

#### Features
- ✅ OTP generation
- ✅ Session-based flow
- 📧 Email integration ready (commented out)

---

### 2.3 validationotp(request)

**URL**: `/validationotp/`  
**Name**: `validationotp`  
**Methods**: GET, POST  
**Authentication**: Not required (session-based)

#### Purpose
Second step of password reset - validates OTP.

#### Code Flow
```python
def validationotp(request):
    if request.method == "POST":
        uotp = request.POST.get('otp')
        gotp = request.session.get('otp')
        if int(uotp) == gotp:
            return HttpResponseRedirect(reverse('newpassword'))
        return HttpResponse('Invalid OTP')
    return render(request, 'validationotp.html')
```

#### Process
1. Retrieves user-entered OTP
2. Retrieves stored OTP from session
3. Compares both
4. If match: redirects to new password page
5. If mismatch: shows error

#### Features
- ✅ Simple OTP validation
- ✅ Session persistence

---

### 2.4 newpassword(request)

**URL**: `/newpassword/`  
**Name**: `newpassword`  
**Methods**: GET, POST  
**Authentication**: Not required (session-based)

#### Purpose
Final step of password reset - sets new password.

#### Code Flow
```python
def newpassword(request):
    un = request.session.get('username')
    Uo = User.objects.get(username=un)
    if request.method == "POST":
        pw = request.POST.get('Password')
        cpw = request.POST.get('CPassword')
        if pw == cpw:
            Uo.set_password(pw)
            Uo.save()
            return HttpResponseRedirect(reverse('user_login'))
        return HttpResponse("Password Doesnot Matching")
    return render(request, 'newpassword.html')
```

#### Process
1. Retrieves username from session
2. Gets User object
3. User enters new password twice
4. Validates both passwords match
5. Saves new password
6. Redirects to login page

#### Features
- ✅ Password confirmation
- ✅ Password hashing
- ✅ Redirects to login

---

## 3. OTP Login Views

### 3.1 login_with_otp(request)

**URL**: `/login_with_otp/`  
**Name**: `login_with_otp`  
**Methods**: GET, POST  
**Authentication**: Not required

#### Purpose
Alternative login method using OTP instead of password.

#### Code Flow
```python
def login_with_otp(request):
    if request.method == "POST":
        un = request.POST.get('username')
        UO = User.objects.get(username=un)
        if UO:
            otp = random.randint(1000, 9999)
            print(otp)
            request.session['username'] = un
            request.session['otp'] = otp
            return HttpResponseRedirect(reverse('login_with_otp_validation'))
        return HttpResponse('User Not Found')
    return render(request, 'login_with_otp.html')
```

#### Process
1. User enters username
2. System verifies user exists
3. Generates OTP
4. Stores in session
5. Redirects to OTP validation

---

### 3.2 login_with_otp_validation(request)

**URL**: `/login_with_otp_validation/`  
**Name**: `login_with_otp_validation`  
**Methods**: GET, POST  
**Authentication**: Not required (session-based)

#### Purpose
Validates OTP and logs user in.

#### Code Flow
```python
def login_with_otp_validation(request):
    if request.method == "POST":
        uotp = request.POST.get('otp')
        gotp = request.session.get('otp')
        un = request.session.get('username')
        if int(uotp) == gotp:
            UO = User.objects.get(username=un)
            login(request, UO)
            return HttpResponseRedirect(reverse('home'))
        else:
            return HttpResponse('Invalid Cresdentials')
    return render(request, 'login_with_otp_validation.html')
```

#### Process
1. Validates OTP
2. If valid: logs user in
3. Redirects to home
4. If invalid: shows error

---

## 4. Profile Management

### 4.1 edit_profile(request)

**URL**: `/edit_profile/`  
**Name**: `edit_profile`  
**Methods**: GET, POST  
**Authentication**: Required (session-based)

#### Purpose
Allows users to edit their profile information.

#### Code Flow

##### GET Request
```python
un = request.session.get('username')
UO = User.objects.get(username=un)
PO = Profile_Data.objects.get(username=UO)
d = {'UO': UO, 'PO': PO}
return render(request, 'edit_profile.html', d)
```

##### POST Request
```python
First_Name = request.POST.get('edit_firstname')
Lastt_Name = request.POST.get('edit_lastname')
Email = request.POST.get('edit_email')
Phone = request.POST.get('edit_phone')
Addresh = request.POST.get('edit_addresh')

UO.first_name = First_Name
UO.last_name = Lastt_Name
UO.email = Email
PO.Phone = Phone
PO.Addresh = Addresh
UO.save()
PO.save()
return HttpResponseRedirect(reverse('home'))
```

#### Editable Fields
- **User Model**: first_name, last_name, email
- **Profile Model**: Phone, Addresh (Address)

#### Features
- ✅ Updates both User and Profile models
- ✅ Preserves other profile data
- ✅ Simple form processing

---

## 5. Student Admin Views

### 5.1 is_student_admin(user)

**Type**: Helper function  
**Purpose**: Check if user has admin privileges

#### Code
```python
def is_student_admin(user):
    try:
        profile = Profile_Data.objects.get(username=user)
        return profile.is_student_admin()
    except Profile_Data.DoesNotExist:
        return False
```

#### Returns
- `True`: If user has 'admin' or 'super_admin' role
- `False`: Otherwise

---

### 5.2 student_admin(request)

**URL**: `/student-admin/`  
**Name**: `student_admin`  
**Method**: GET (with query parameters)  
**Authentication**: Required + Admin Role

#### Purpose
Displays comprehensive student management dashboard with filtering, search, and analytics.

#### Permission Check
```python
if not is_student_admin(request.user):
    messages.error(request, 'You do not have permission to access this page.')
    return HttpResponseRedirect(reverse('home'))
```

#### Features

##### 1. Filtering System
```python
filter_form = StudentFilterForm(request.GET or None)
students = Profile_Data.objects.filter(role='student').select_related('username')

if filter_form.is_valid():
    if filter_form.cleaned_data.get('year'):
        students = students.filter(year=filter_form.cleaned_data['year'])
    
    if filter_form.cleaned_data.get('branch'):
        students = students.filter(branch=filter_form.cleaned_data['branch'])
    
    if filter_form.cleaned_data.get('class_section'):
        students = students.filter(class_section=filter_form.cleaned_data['class_section'])
```

**Filter Options**:
- Year (1st, 2nd, 3rd, 4th)
- Branch (CSE, ECE, ME, etc.)
- Class Section (A, B, C, D)

##### 2. Search Functionality
```python
if filter_form.cleaned_data.get('search'):
    search_term = filter_form.cleaned_data['search']
    students = students.filter(
        Q(username__first_name__icontains=search_term) |
        Q(username__last_name__icontains=search_term) |
        Q(username__username__icontains=search_term) |
        Q(student_id__icontains=search_term)
    )
```

**Search Fields**:
- First Name
- Last Name
- Username
- Student ID

##### 3. Statistics
```python
stats = {
    'total_students': Profile_Data.objects.filter(role='student').count(),
    'total_branches': Profile_Data.objects.filter(role='student').values('branch').distinct().count(),
    'total_years': Profile_Data.objects.filter(role='student').values('year').distinct().count(),
    'new_this_month': Profile_Data.objects.filter(
        role='student',
        enrollment_date__month=timezone.now().month,
        enrollment_date__year=timezone.now().year
    ).count(),
}
```

**Statistics Provided**:
- Total students in system
- Number of different branches
- Number of active years
- New enrollments this month

##### 4. Analytics
```python
# Branch-wise statistics
branch_stats = Profile_Data.objects.filter(role='student').values('branch').annotate(
    count=Count('id')
).order_by('-count')

# Year-wise statistics
year_stats = Profile_Data.objects.filter(role='student').values('year').annotate(
    count=Count('id')
).order_by('year')
```

##### 5. Pagination
```python
paginator = Paginator(students, 12)  # 12 students per page
page_number = request.GET.get('page')
page_obj = paginator.get_page(page_number)
```

#### Context Data
```python
context = {
    'filter_form': filter_form,
    'students': page_obj,
    'stats': stats,
    'branch_stats': branch_stats,
    'year_stats': year_stats,
    'total_filtered': students.count(),
}
```

---

### 5.3 student_detail(request, student_id)

**URL**: `/student-admin/student/<int:student_id>/`  
**Name**: `student_detail`  
**Method**: GET  
**Authentication**: Required + Admin Role

#### Purpose
Shows detailed information about a specific student.

#### Code Flow
```python
@login_required
def student_detail(request, student_id):
    if not is_student_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return HttpResponseRedirect(reverse('home'))
    
    try:
        student = get_object_or_404(Profile_Data, id=student_id, role='student')
        context = {'student': student}
        return render(request, 'student_admin/student_detail.html', context)
    except Exception as e:
        messages.error(request, f'An error occurred: {str(e)}')
        return HttpResponseRedirect(reverse('student_admin'))
```

#### Features
- ✅ Uses `get_object_or_404` for automatic 404 handling
- ✅ Ensures target user is a student (role='student')
- ✅ Permission checking
- ✅ Error handling with redirect

---

### 5.4 export_students(request)

**URL**: `/student-admin/export/`  
**Name**: `export_students`  
**Method**: GET (with query parameters)  
**Authentication**: Required + Admin Role

#### Purpose
Exports student data in JSON or CSV format.

#### Code Flow

##### 1. Permission Check
```python
if not is_student_admin(request.user):
    return JsonResponse({'error': 'Permission denied'}, status=403)
```

##### 2. Get Format Type
```python
format_type = request.GET.get('format', 'json')
```

##### 3. Apply Filters
```python
filter_form = StudentFilterForm(request.GET or None)
students = Profile_Data.objects.filter(role='student').select_related('username')

if filter_form.is_valid():
    if filter_form.cleaned_data.get('year'):
        students = students.filter(year=filter_form.cleaned_data['year'])
    # ... other filters
```

##### 4. Prepare Data
```python
students_data = []
for student in students:
    students_data.append({
        'id': student.id,
        'student_id': student.student_id or '',
        'name': student.get_full_name(),
        'username': student.username.username,
        'email': student.username.email,
        'phone': student.Phone,
        'address': student.Addresh,
        'year': student.get_year_display() if student.year else '',
        'branch': student.get_branch_display() if student.branch else '',
        'class_section': student.get_class_section_display() if student.class_section else '',
        'enrollment_date': student.enrollment_date.strftime('%Y-%m-%d') if student.enrollment_date else '',
    })
```

##### 5. CSV Export
```python
if format_type == 'csv':
    import csv
    from django.http import HttpResponse
    
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="students.csv"'
    
    writer = csv.DictWriter(response, fieldnames=students_data[0].keys() if students_data else [])
    writer.writeheader()
    for student in students_data:
        writer.writerow(student)
    
    return response
```

##### 6. JSON Export
```python
else:
    return JsonResponse({
        'students': students_data,
        'total': len(students_data)
    })
```

#### Export Formats
1. **JSON**: Returns JSON response with student array
2. **CSV**: Returns downloadable CSV file

#### Exported Fields
- ID
- Student ID
- Full Name
- Username
- Email
- Phone
- Address
- Year (display name)
- Branch (display name)
- Class Section (display name)
- Enrollment Date

---

## 6. College Admin Views

### 6.1 collegeadmin_register(request)

**URL**: `/collegeadmin_register/`  
**Name**: `collegeadmin_register`  
**Methods**: GET, POST  
**Authentication**: Not required

#### Purpose
Registers new college administrators with admin privileges.

#### Key Differences from Student Registration
1. Uses `AdminForm` instead of `ProfileForm`
2. Sets `role='admin'` instead of `role='student'`
3. Doesn't require student-specific fields

#### Code Flow
Similar to `user_register()` but:
```python
MAFDO = AFDO.save(commit=False)
MAFDO.username = MUFDO
MAFDO.role = 'admin'  # Admin role
MAFDO.save()
```

---

### 6.2 collegeadmin_home(request)

**URL**: `/collegeadmin_home/`  
**Name**: `collegeadmin_home`  
**Method**: GET (with query parameters)  
**Authentication**: Not required (should be added)

#### Purpose
College admin dashboard - similar to `student_admin()` view.

#### Features
- Same filtering system as student_admin
- Same statistics
- Same pagination
- Same analytics

#### ⚠️ Issue
Should have permission checking like:
```python
if not is_student_admin(request.user):
    return HttpResponseRedirect(reverse('home'))
```

---

## 7. Error Handling

### 7.1 safe_view_wrapper(view_func)

**Type**: Decorator  
**Purpose**: Adds generic error handling to views

#### Code
```python
def safe_view_wrapper(view_func):
    def wrapper(request, *args, **kwargs):
        try:
            return view_func(request, *args, **kwargs)
        except Exception as e:
            messages.error(request, f'An unexpected error occurred. Please try again.')
            return HttpResponseRedirect(reverse('home'))
    return wrapper
```

#### Usage
```python
@safe_view_wrapper
def my_view(request):
    # View code here
```

#### Benefits
- Centralized error handling
- Prevents 500 errors from being shown to users
- Provides user-friendly error messages
- Always redirects safely

---

## Performance Optimizations

### 1. select_related()
```python
students = Profile_Data.objects.filter(role='student').select_related('username')
```
**Purpose**: Reduces database queries by fetching related User objects in a single query

### 2. values() and annotate()
```python
branch_stats = Profile_Data.objects.filter(role='student').values('branch').annotate(
    count=Count('id')
).order_by('-count')
```
**Purpose**: Performs aggregation in database, not in Python

### 3. Pagination
```python
paginator = Paginator(students, 12)
```
**Purpose**: Limits memory usage and improves page load times

---

## Security Best Practices

### 1. Permission Checking
```python
if not is_student_admin(request.user):
    messages.error(request, 'You do not have permission to access this page.')
    return HttpResponseRedirect(reverse('home'))
```

### 2. Login Required Decorator
```python
@login_required
def user_logout(request):
```

### 3. Password Hashing
```python
MUFDO.set_password(pw)  # Never save plain passwords
```

### 4. CSRF Protection
Django automatically adds CSRF protection to all POST requests

### 5. SQL Injection Prevention
Using Django ORM prevents SQL injection attacks

---

## Improvements Needed

### Security
1. Add `@login_required` to `Change_password`, `edit_profile`
2. Add old password verification in `Change_password`
3. Add rate limiting for OTP generation
4. Add OTP expiration time
5. Clear OTP from session after use
6. Add permission check to `collegeadmin_home`

### Validation
1. Add password strength validation
2. Add email validation and verification
3. Add phone number format validation
4. Add file size limits for profile pictures

### Error Handling
1. Add specific error messages for different scenarios
2. Log errors for debugging
3. Add user-friendly 404 and 500 pages

### Features
1. Add email verification on registration
2. Add "Remember Me" functionality
3. Add password strength meter
4. Add profile picture cropping
5. Add bulk import for students

---

## Related Files
- **forms.py**: Contains form definitions used by views
- **models.py**: Defines database models queried by views
- **urls.py**: Maps URLs to these view functions
- **templates/**: HTML templates rendered by views
