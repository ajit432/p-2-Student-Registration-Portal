# Models Documentation - app/models.py

## Overview
This file defines the database models for the StudyHub Student Management System. It uses Django's ORM (Object-Relational Mapping) to create database tables and manage data relationships.

---

## Dependencies
```python
from django.db import models
from django.contrib.auth.models import User
```

- **django.db.models**: Provides the base Model class and field types for database schema
- **django.contrib.auth.models.User**: Django's built-in User model for authentication

---

## Choice Fields

### 1. YEAR_CHOICES
```python
YEAR_CHOICES = [
    ('1', 'First Year'),
    ('2', 'Second Year'),
    ('3', 'Third Year'),
    ('4', 'Fourth Year'),
]
```

**Purpose**: Defines academic year options for students  
**Usage**: Used in the `year` field to restrict input to valid academic years  
**Type**: List of tuples (value, display_name)

---

### 2. BRANCH_CHOICES
```python
BRANCH_CHOICES = [
    ('CSE', 'Computer Science Engineering'),
    ('ECE', 'Electronics and Communication Engineering'),
    ('ME', 'Mechanical Engineering'),
    ('CE', 'Civil Engineering'),
    ('EE', 'Electrical Engineering'),
    ('IT', 'Information Technology'),
    ('AI', 'Artificial Intelligence'),
    ('DS', 'Data Science'),
]
```

**Purpose**: Defines engineering branch/department options  
**Usage**: Used in the `branch` field to categorize students by department  
**Type**: List of tuples (abbreviation, full_name)

---

### 3. CLASS_CHOICES
```python
CLASS_CHOICES = [
    ('A', 'Section A'),
    ('B', 'Section B'),
    ('C', 'Section C'),
    ('D', 'Section D'),
]
```

**Purpose**: Defines class section options  
**Usage**: Used in the `class_section` field to organize students into sections  
**Type**: List of tuples (section_code, section_name)

---

### 4. USER_ROLE_CHOICES
```python
USER_ROLE_CHOICES = [
    ('student', 'Student'),
    ('admin', 'Student Admin'),
    ('super_admin', 'Super Admin'),
]
```

**Purpose**: Defines user role hierarchy in the system  
**Usage**: Used in the `role` field to manage permissions and access levels  
**Type**: List of tuples (role_value, role_display)

**Role Hierarchy**:
- **student**: Regular student with basic profile access
- **admin**: Student admin with dashboard and analytics access
- **super_admin**: Full system access including Django admin panel

---

## Models

### Profile_Data Model

```python
class Profile_Data(models.Model):
    # Core fields
    username = models.ForeignKey(User, on_delete=models.CASCADE)
    Phone = models.CharField(max_length=50)
    Addresh = models.CharField(max_length=200)
    Profile_Pic = models.ImageField(upload_to='Profile_photo')
    role = models.CharField(max_length=20, choices=USER_ROLE_CHOICES, default='student')
    
    # Student specific fields
    student_id = models.CharField(max_length=20, blank=True, null=True)
    year = models.CharField(max_length=1, choices=YEAR_CHOICES, blank=True, null=True)
    branch = models.CharField(max_length=5, choices=BRANCH_CHOICES, blank=True, null=True)
    class_section = models.CharField(max_length=1, choices=CLASS_CHOICES, blank=True, null=True)
    enrollment_date = models.DateField(null=True, blank=True)
```

#### Purpose
Extends Django's built-in User model with additional profile information, academic details, and role-based access control.

---

#### Field Descriptions

| Field Name | Type | Description | Constraints |
|------------|------|-------------|-------------|
| **username** | ForeignKey | Links to Django User model | CASCADE deletion, Required |
| **Phone** | CharField | User's phone number | max_length=50, Required |
| **Addresh** | CharField | User's address | max_length=200, Required |
| **Profile_Pic** | ImageField | Profile photo | Uploads to 'Profile_photo/', Required |
| **role** | CharField | User's system role | Choices from USER_ROLE_CHOICES, default='student' |
| **student_id** | CharField | Unique student identifier | max_length=20, Optional (blank, null) |
| **year** | CharField | Academic year | Choices from YEAR_CHOICES, Optional |
| **branch** | CharField | Engineering branch | Choices from BRANCH_CHOICES, Optional |
| **class_section** | CharField | Class section | Choices from CLASS_CHOICES, Optional |
| **enrollment_date** | DateField | Date of enrollment | Optional (null, blank) |

---

#### Field Details

##### 1. username (ForeignKey)
- **Relationship**: One-to-One with Django User model
- **on_delete=CASCADE**: When a User is deleted, the Profile_Data is also deleted
- **Purpose**: Links additional profile data to the authentication user

##### 2. Phone (CharField)
- **Type**: Text field for phone numbers
- **Validation**: Min 10 characters (enforced in forms.py)
- **Purpose**: Contact information

##### 3. Addresh (CharField)
- **Type**: Text field for address
- **Purpose**: Physical address storage
- **Note**: Field name has typo ("Addresh" instead of "Address")

##### 4. Profile_Pic (ImageField)
- **Upload Path**: `media/Profile_photo/`
- **Purpose**: Stores user profile pictures
- **Requirements**: Pillow library must be installed
- **Supported Formats**: JPG, PNG, JPEG, etc.

##### 5. role (CharField)
- **Default**: 'student'
- **Purpose**: Implements role-based access control
- **Usage**: Controls which features users can access

##### 6. student_id (CharField)
- **Optional**: Can be blank/null
- **Purpose**: Unique identifier for student records
- **Usage**: Academic tracking and identification

##### 7. year (CharField)
- **Optional**: Can be blank/null for non-students
- **Purpose**: Tracks which academic year student is in
- **Values**: '1', '2', '3', '4'

##### 8. branch (CharField)
- **Optional**: Can be blank/null
- **Purpose**: Department/specialization tracking
- **Values**: 'CSE', 'ECE', 'ME', 'CE', 'EE', 'IT', 'AI', 'DS'

##### 9. class_section (CharField)
- **Optional**: Can be blank/null
- **Purpose**: Class section organization
- **Values**: 'A', 'B', 'C', 'D'

##### 10. enrollment_date (DateField)
- **Optional**: Can be blank/null
- **Purpose**: Tracks when student joined
- **Validation**: Cannot be future date (enforced in forms.py)
- **Usage**: Used for "new students this month" analytics

---

#### Model Methods

##### 1. `__str__(self)`
```python
def __str__(self):
    return self.username.username
```

**Purpose**: String representation of the model  
**Returns**: Username of the associated User  
**Usage**: Django admin panel, debugging, logging

**Example**:
```python
profile = Profile_Data.objects.get(id=1)
print(profile)  # Output: "john_doe"
```

---

##### 2. `get_full_name(self)`
```python
def get_full_name(self):
    return f"{self.username.first_name} {self.username.last_name}"
```

**Purpose**: Returns user's complete name  
**Returns**: Concatenated first and last name  
**Usage**: Display in templates, reports, exports

**Example**:
```python
profile = Profile_Data.objects.get(id=1)
print(profile.get_full_name())  # Output: "John Doe"
```

---

##### 3. `is_student_admin(self)`
```python
def is_student_admin(self):
    return self.role == 'admin' or self.role == 'super_admin'
```

**Purpose**: Check if user has admin privileges  
**Returns**: Boolean (True if admin or super_admin, False otherwise)  
**Usage**: Permission checks, conditional rendering in templates

**Example**:
```python
profile = Profile_Data.objects.get(username=request.user)
if profile.is_student_admin():
    # Show admin dashboard
    return redirect('student_admin')
else:
    # Show regular home page
    return redirect('home')
```

---

## Database Relationships

### Entity Relationship Diagram

```
┌─────────────────┐         1:1          ┌──────────────────┐
│   Django User   │◄────────────────────►│  Profile_Data    │
├─────────────────┤                       ├──────────────────┤
│ id (PK)        │                       │ id (PK)          │
│ username       │                       │ username_id (FK) │
│ password       │                       │ Phone            │
│ first_name     │                       │ Addresh          │
│ last_name      │                       │ Profile_Pic      │
│ email          │                       │ role             │
│ is_active      │                       │ student_id       │
│ is_staff       │                       │ year             │
│ is_superuser   │                       │ branch           │
│ date_joined    │                       │ class_section    │
└─────────────────┘                       │ enrollment_date  │
                                          └──────────────────┘
```

---

## Database Tables (After Migration)

### Table: app_profile_data

| Column | Type | Null | Key | Default | Extra |
|--------|------|------|-----|---------|-------|
| id | integer | NO | PRI | NULL | auto_increment |
| username_id | integer | NO | FK | NULL | references auth_user(id) |
| Phone | varchar(50) | NO | | NULL | |
| Addresh | varchar(200) | NO | | NULL | |
| Profile_Pic | varchar(100) | NO | | NULL | |
| role | varchar(20) | NO | | 'student' | |
| student_id | varchar(20) | YES | | NULL | |
| year | varchar(1) | YES | | NULL | |
| branch | varchar(5) | YES | | NULL | |
| class_section | varchar(1) | YES | | NULL | |
| enrollment_date | date | YES | | NULL | |

---

## Usage Examples

### Creating a Student Profile
```python
from django.contrib.auth.models import User
from app.models import Profile_Data

# Create user
user = User.objects.create_user(
    username='john_doe',
    email='john@example.com',
    password='secure_password',
    first_name='John',
    last_name='Doe'
)

# Create profile
profile = Profile_Data.objects.create(
    username=user,
    Phone='1234567890',
    Addresh='123 Main St, City',
    Profile_Pic='profile_photos/john.jpg',
    role='student',
    student_id='STU2024001',
    year='1',
    branch='CSE',
    class_section='A',
    enrollment_date='2024-01-15'
)
```

### Querying Students
```python
# Get all CSE students
cse_students = Profile_Data.objects.filter(branch='CSE')

# Get all first-year students
first_year = Profile_Data.objects.filter(year='1')

# Get all admin users
admins = Profile_Data.objects.filter(role__in=['admin', 'super_admin'])

# Get students enrolled this month
from django.utils import timezone
this_month = Profile_Data.objects.filter(
    enrollment_date__month=timezone.now().month,
    enrollment_date__year=timezone.now().year
)
```

### Updating Profile
```python
profile = Profile_Data.objects.get(username__username='john_doe')
profile.year = '2'
profile.Phone = '0987654321'
profile.save()
```

---

## Admin Panel Integration

The model is registered in `admin.py`:
```python
admin.site.register(Profile_Data)
```

This allows:
- Viewing all profiles in Django admin
- Creating/editing profiles through admin interface
- Bulk operations on profile data
- Filtering and searching profiles

---

## Best Practices

1. **Always use `set_password()` for User passwords**
   ```python
   user.set_password('plain_password')  # Hashes the password
   user.save()
   ```

2. **Check for existing username/email before creation**
   ```python
   if User.objects.filter(username='john').exists():
       raise ValidationError("Username already exists")
   ```

3. **Use `select_related()` for optimization**
   ```python
   # Reduces database queries
   profiles = Profile_Data.objects.select_related('username').all()
   ```

4. **Validate enrollment_date is not in future**
   ```python
   if enrollment_date > timezone.now().date():
       raise ValidationError("Enrollment date cannot be in future")
   ```

---

## Security Considerations

1. **CASCADE Deletion**: When a User is deleted, Profile_Data is automatically deleted
2. **Role-based Access**: Use `is_student_admin()` method to check permissions
3. **Image Upload**: Profile pictures are stored in `media/Profile_photo/` directory
4. **Data Validation**: Always validate input through forms before saving

---

## Future Enhancements

1. Add `created_at` and `updated_at` timestamp fields
2. Add `is_active` boolean for soft deletion
3. Add `guardian_phone` and `guardian_email` fields
4. Create separate model for academic records
5. Add `department` foreign key for better organization
6. Add validation for unique `student_id`
7. Consider renaming `Addresh` to `Address` for consistency

---

## Migration History

- **0001_initial.py**: Initial Profile_Data model creation
- **0002_profile_data_branch_profile_data_class_section_and_more.py**: Added student-specific fields
- **0003_alter_profile_data_enrollment_date.py**: Modified enrollment_date field constraints

---

## Related Files
- **forms.py**: Contains ProfileForm and AdminForm for data input
- **views.py**: Contains views that query and manipulate Profile_Data
- **admin.py**: Registers model for Django admin panel
- **urls.py**: Defines routes for profile-related views
