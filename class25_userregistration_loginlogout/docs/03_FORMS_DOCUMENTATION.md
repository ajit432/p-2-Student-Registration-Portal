# Forms Documentation - app/forms.py

## Overview
This file contains all Django form classes for the StudyHub Student Management System. Forms handle data validation, rendering HTML inputs, and data cleaning before saving to the database.

---

## Dependencies
```python
from django import forms
from .models import *
```

- **django.forms**: Provides form classes and field types
- **.models**: Imports all models (User, Profile_Data) and choice constants

---

## Form Classes

## 1. UserForm

**Purpose**: Handles user registration data (Django's built-in User model)  
**Model**: `django.contrib.auth.models.User`  
**Type**: ModelForm

### Code
```python
class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput())
    
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'username', 'password']
        help_texts = {'username': ''}
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter first name'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter last name'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter email address'}),
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter username'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter password'}),
        }
```

---

### Fields

| Field Name | Type | Widget | Required | Placeholder |
|------------|------|--------|----------|-------------|
| first_name | CharField | TextInput | Yes | "Enter first name" |
| last_name | CharField | TextInput | Yes | "Enter last name" |
| email | EmailField | EmailInput | Yes | "Enter email address" |
| username | CharField | TextInput | Yes | "Enter username" |
| password | CharField | PasswordInput | Yes | "Enter password" |

---

### Field Details

#### 1. first_name
- **Type**: CharField
- **Max Length**: 150 (from User model)
- **Purpose**: User's first name
- **Widget**: TextInput with Bootstrap class `form-control`

#### 2. last_name
- **Type**: CharField
- **Max Length**: 150 (from User model)
- **Purpose**: User's last name
- **Widget**: TextInput with Bootstrap class `form-control`

#### 3. email
- **Type**: EmailField
- **Max Length**: 254 (from User model)
- **Purpose**: User's email address
- **Widget**: EmailInput (HTML5 email input)
- **Validation**: Automatic email format validation

#### 4. username
- **Type**: CharField
- **Max Length**: 150 (from User model)
- **Purpose**: Unique username for login
- **Help Text**: Empty string (removes Django's default help text)
- **Widget**: TextInput with Bootstrap class
- **Validation**: Custom validation (see below)

#### 5. password
- **Type**: CharField
- **Widget**: PasswordInput (hides input)
- **Purpose**: User's password
- **Note**: Must be hashed before saving (done in views.py)

---

### Meta Class

```python
class Meta:
    model = User
    fields = ['first_name', 'last_name', 'email', 'username', 'password']
    help_texts = {'username': ''}
    widgets = {...}
```

**Explanation**:
- **model**: Links form to Django's User model
- **fields**: Specifies which User model fields to include
- **help_texts**: Overrides default help text (removes username hint)
- **widgets**: Customizes HTML rendering with Bootstrap classes

---

### Custom Validation

#### clean_username()
```python
def clean_username(self):
    name = self.cleaned_data.get('username')
    if len(name) > 3:
        return name
    raise forms.ValidationError("Username must be at least 4 characters long")
```

**Purpose**: Validates username length  
**Rule**: Username must be at least 4 characters  
**Returns**: Cleaned username if valid  
**Raises**: ValidationError if username is too short

**Example**:
```python
# Valid usernames
"john"  ✅ (4 characters)
"alice2024"  ✅ (9 characters)

# Invalid usernames
"abc"  ❌ (3 characters) - raises ValidationError
"jo"  ❌ (2 characters) - raises ValidationError
```

---

### Widget Attributes

All fields use:
- **class**: `form-control` (Bootstrap styling)
- **placeholder**: Descriptive placeholder text

#### Benefits:
1. Consistent styling across the application
2. User-friendly placeholders guide input
3. Bootstrap integration for responsive design
4. HTML5 input types (email) for better mobile experience

---

### Usage Example

```python
# In views.py
from .forms import UserForm

# GET request - display empty form
form = UserForm()
return render(request, 'register.html', {'form': form})

# POST request - process submitted data
form = UserForm(request.POST)
if form.is_valid():
    user = form.save(commit=False)
    user.set_password(form.cleaned_data['password'])  # Hash password
    user.save()
```

---

## 2. ProfileForm

**Purpose**: Handles student profile data  
**Model**: `Profile_Data`  
**Type**: ModelForm

### Code
```python
class ProfileForm(forms.ModelForm):
    enrollment_date = forms.DateField(
        required=True,
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        help_text='Select your enrollment date'
    )
    
    class Meta:
        model = Profile_Data
        exclude = ['username', 'role']
        widgets = {
            'Phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone number'}),
            'Addresh': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter address'}),
            'Profile_Pic': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
            'student_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter student ID'}),
            'year': forms.Select(attrs={'class': 'form-select'}),
            'branch': forms.Select(attrs={'class': 'form-select'}),
            'class_section': forms.Select(attrs={'class': 'form-select'}),
        }
```

---

### Fields

| Field Name | Type | Widget | Required | Validation |
|------------|------|--------|----------|------------|
| Phone | CharField | TextInput | Yes | Min 10 chars |
| Addresh | CharField | TextInput | Yes | - |
| Profile_Pic | ImageField | FileInput | Yes | Image files only |
| student_id | CharField | TextInput | No | - |
| year | CharField | Select | No | YEAR_CHOICES |
| branch | CharField | Select | No | BRANCH_CHOICES |
| class_section | CharField | Select | No | CLASS_CHOICES |
| enrollment_date | DateField | DateInput | Yes | Not in future |

---

### Field Details

#### 1. Phone
- **Type**: CharField (max_length=50)
- **Widget**: TextInput
- **Validation**: Minimum 10 characters (see custom validation)
- **Purpose**: Contact phone number

#### 2. Addresh (Address)
- **Type**: CharField (max_length=200)
- **Widget**: TextInput
- **Purpose**: Physical address
- **Note**: Field name has typo in model

#### 3. Profile_Pic
- **Type**: ImageField
- **Widget**: FileInput with `accept='image/*'`
- **Purpose**: User's profile photo
- **Upload Path**: `media/Profile_photo/`
- **Accepted**: Image files only (jpg, png, gif, etc.)

#### 4. student_id
- **Type**: CharField (max_length=20)
- **Widget**: TextInput
- **Required**: No (blank=True, null=True in model)
- **Purpose**: Unique student identification number

#### 5. year
- **Type**: CharField (max_length=1)
- **Widget**: Select dropdown
- **Choices**: YEAR_CHOICES ('1', '2', '3', '4')
- **Required**: No
- **Purpose**: Academic year classification

#### 6. branch
- **Type**: CharField (max_length=5)
- **Widget**: Select dropdown
- **Choices**: BRANCH_CHOICES (CSE, ECE, ME, etc.)
- **Required**: No
- **Purpose**: Engineering branch/department

#### 7. class_section
- **Type**: CharField (max_length=1)
- **Widget**: Select dropdown
- **Choices**: CLASS_CHOICES (A, B, C, D)
- **Required**: No
- **Purpose**: Class section assignment

#### 8. enrollment_date
- **Type**: DateField
- **Widget**: DateInput with `type='date'` (HTML5 date picker)
- **Required**: Yes (overridden from model)
- **Help Text**: "Select your enrollment date"
- **Validation**: Cannot be in the future (see custom validation)

---

### Meta Class

```python
class Meta:
    model = Profile_Data
    exclude = ['username', 'role']
    widgets = {...}
```

**Explanation**:
- **model**: Links to Profile_Data model
- **exclude**: Excludes 'username' (set in view) and 'role' (set programmatically)
- **widgets**: Customizes rendering for each field

**Why exclude username and role?**
- `username`: Set in views.py after user creation
- `role`: Set programmatically based on registration type (student/admin)

---

### Custom Validations

#### 1. clean_Phone()
```python
def clean_Phone(self):
    phone = self.cleaned_data.get('Phone')
    if len(phone) > 9:
        return phone
    raise forms.ValidationError("Phone number must be at least 10 characters long")
```

**Purpose**: Validates phone number length  
**Rule**: Phone must be at least 10 characters  
**Logic**: `len(phone) > 9` means 10 or more characters

**Example**:
```python
"1234567890"  ✅ (10 digits)
"+91-9876543210"  ✅ (15 characters)
"123456789"  ❌ (9 digits) - raises ValidationError
```

#### 2. clean_enrollment_date()
```python
def clean_enrollment_date(self):
    enrollment_date = self.cleaned_data.get('enrollment_date')
    if enrollment_date:
        from django.utils import timezone
        today = timezone.now().date()
        if enrollment_date > today:
            raise forms.ValidationError("Enrollment date cannot be in the future.")
    return enrollment_date
```

**Purpose**: Prevents future enrollment dates  
**Rule**: Enrollment date must be today or in the past  
**Process**:
1. Gets enrollment_date from cleaned data
2. Gets current date using timezone-aware method
3. Compares dates
4. Raises error if enrollment_date is in future

**Example**:
```python
# If today is 2024-03-15
"2024-03-15"  ✅ (today)
"2024-03-10"  ✅ (past)
"2024-03-20"  ❌ (future) - raises ValidationError
```

---

### Widget Attributes

#### TextInput Fields (Phone, Addresh, student_id)
```python
attrs={'class': 'form-control', 'placeholder': '...'}
```

#### FileInput (Profile_Pic)
```python
attrs={'class': 'form-control', 'accept': 'image/*'}
```
- **accept='image/*'**: Browser-level filtering for image files only

#### Select Fields (year, branch, class_section)
```python
attrs={'class': 'form-select'}
```
- Uses `form-select` (Bootstrap 5 class for dropdowns)

#### DateInput (enrollment_date)
```python
attrs={'class': 'form-control', 'type': 'date'}
```
- **type='date'**: HTML5 date picker widget
- Provides native date picker on modern browsers
- Mobile-friendly date selection

---

### Usage Example

```python
# In views.py
from .forms import ProfileForm

# GET request
profile_form = ProfileForm()

# POST request with file upload
profile_form = ProfileForm(request.POST, request.FILES)
if profile_form.is_valid():
    profile = profile_form.save(commit=False)
    profile.username = user_object
    profile.role = 'student'
    profile.save()
```

**Note**: Must include `request.FILES` for image upload to work!

---

## 3. AdminForm

**Purpose**: Handles college admin profile data  
**Model**: `Profile_Data`  
**Type**: ModelForm

### Code
```python
class AdminForm(forms.ModelForm):
    class Meta:
        model = Profile_Data
        exclude = ['username', 'enrollment_date', 'role', 'student_id', 'year', 'branch', 'class_section']
        widgets = {
            'Phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone number'}),
            'Addresh': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter address'}),
            'Profile_Pic': forms.FileInput(attrs={'class': 'form-control', 'accept': 'image/*'}),
        }

    def clean_Phone(self):
        phone = self.cleaned_data.get('Phone')
        if len(phone) > 9:
            return phone
        raise forms.ValidationError("Phone number must be at least 10 characters long")
```

---

### Fields

| Field Name | Type | Widget | Required |
|------------|------|--------|----------|
| Phone | CharField | TextInput | Yes |
| Addresh | CharField | TextInput | Yes |
| Profile_Pic | ImageField | FileInput | Yes |

---

### Key Differences from ProfileForm

| Aspect | ProfileForm | AdminForm |
|--------|-------------|-----------|
| **Purpose** | Student registration | Admin registration |
| **Excluded Fields** | username, role | username, role, enrollment_date, student_id, year, branch, class_section |
| **Academic Fields** | Included | Excluded (not needed for admins) |
| **enrollment_date** | Required | Excluded |

---

### Why Different Forms?

**ProfileForm** (for students):
- Includes academic fields (year, branch, section, student_id)
- Requires enrollment_date
- More comprehensive

**AdminForm** (for admins):
- Only includes basic profile info
- No academic fields (admins aren't students)
- Simpler, focused on contact information

---

### Custom Validation

Same as ProfileForm:
```python
def clean_Phone(self):
    phone = self.cleaned_data.get('Phone')
    if len(phone) > 9:
        return phone
    raise forms.ValidationError("Phone number must be at least 10 characters long")
```

---

### Usage Example

```python
# In views.py - collegeadmin_register
from .forms import AdminForm

admin_form = AdminForm(request.POST, request.FILES)
if admin_form.is_valid():
    profile = admin_form.save(commit=False)
    profile.username = user_object
    profile.role = 'admin'  # Set admin role
    profile.save()
```

---

## 4. StudentFilterForm

**Purpose**: Filters and searches student list in admin dashboard  
**Model**: None (not a ModelForm)  
**Type**: Regular Form

### Code
```python
class StudentFilterForm(forms.Form):
    year = forms.ChoiceField(
        choices=[('', 'All Years')] + YEAR_CHOICES, 
        required=False, 
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    branch = forms.ChoiceField(
        choices=[('', 'All Branches')] + BRANCH_CHOICES, 
        required=False, 
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    class_section = forms.ChoiceField(
        choices=[('', 'All Sections')] + CLASS_CHOICES, 
        required=False, 
        widget=forms.Select(attrs={'class': 'form-select'})
    )
    search = forms.CharField(
        max_length=100, 
        required=False, 
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Search by name or student ID'})
    )
```

---

### Fields

| Field Name | Type | Required | Purpose |
|------------|------|----------|---------|
| year | ChoiceField | No | Filter by academic year |
| branch | ChoiceField | No | Filter by branch/department |
| class_section | ChoiceField | No | Filter by class section |
| search | CharField | No | Search by name/student ID |

---

### Field Details

#### 1. year
- **Type**: ChoiceField
- **Choices**: `[('', 'All Years')] + YEAR_CHOICES`
  - Empty option: "All Years" (shows all)
  - Regular options: '1', '2', '3', '4'
- **Required**: False (optional filter)
- **Widget**: Select dropdown with `form-select` class

**Choices Structure**:
```python
[
    ('', 'All Years'),      # Default - no filtering
    ('1', 'First Year'),
    ('2', 'Second Year'),
    ('3', 'Third Year'),
    ('4', 'Fourth Year'),
]
```

#### 2. branch
- **Type**: ChoiceField
- **Choices**: `[('', 'All Branches')] + BRANCH_CHOICES`
  - Empty option: "All Branches"
  - Regular options: CSE, ECE, ME, CE, EE, IT, AI, DS
- **Required**: False
- **Widget**: Select dropdown

**Choices Structure**:
```python
[
    ('', 'All Branches'),   # Default
    ('CSE', 'Computer Science Engineering'),
    ('ECE', 'Electronics and Communication Engineering'),
    # ... etc
]
```

#### 3. class_section
- **Type**: ChoiceField
- **Choices**: `[('', 'All Sections')] + CLASS_CHOICES`
  - Empty option: "All Sections"
  - Regular options: A, B, C, D
- **Required**: False
- **Widget**: Select dropdown

**Choices Structure**:
```python
[
    ('', 'All Sections'),   # Default
    ('A', 'Section A'),
    ('B', 'Section B'),
    ('C', 'Section C'),
    ('D', 'Section D'),
]
```

#### 4. search
- **Type**: CharField
- **Max Length**: 100
- **Required**: False
- **Widget**: TextInput with search placeholder
- **Purpose**: Free-text search

---

### Form Type: Regular Form vs ModelForm

**Why not ModelForm?**
- Doesn't map to a database model
- Used for filtering, not creating/updating records
- Processes GET parameters from URL query string

**Structure**:
```python
class StudentFilterForm(forms.Form):  # Not forms.ModelForm
```

---

### Usage in Views

```python
# In student_admin view
filter_form = StudentFilterForm(request.GET or None)

students = Profile_Data.objects.filter(role='student')

if filter_form.is_valid():
    # Filter by year
    if filter_form.cleaned_data.get('year'):
        students = students.filter(year=filter_form.cleaned_data['year'])
    
    # Filter by branch
    if filter_form.cleaned_data.get('branch'):
        students = students.filter(branch=filter_form.cleaned_data['branch'])
    
    # Filter by section
    if filter_form.cleaned_data.get('class_section'):
        students = students.filter(class_section=filter_form.cleaned_data['class_section'])
    
    # Search
    if filter_form.cleaned_data.get('search'):
        search_term = filter_form.cleaned_data['search']
        students = students.filter(
            Q(username__first_name__icontains=search_term) |
            Q(username__last_name__icontains=search_term) |
            Q(username__username__icontains=search_term) |
            Q(student_id__icontains=search_term)
        )
```

---

### URL Query String Examples

```
# No filters - shows all students
/student-admin/

# Filter by year only
/student-admin/?year=1

# Filter by branch only
/student-admin/?branch=CSE

# Multiple filters
/student-admin/?year=1&branch=CSE&class_section=A

# Search query
/student-admin/?search=john

# Combined filters and search
/student-admin/?year=2&branch=ECE&search=alice
```

---

### How "All" Options Work

When user selects "All Years":
- Value is empty string: `''`
- `cleaned_data.get('year')` returns `''`
- Empty string is falsy in Python
- Filter is not applied

```python
if filter_form.cleaned_data.get('year'):  # '' is falsy, block skipped
    students = students.filter(year=filter_form.cleaned_data['year'])
```

When user selects "First Year":
- Value is `'1'`
- `cleaned_data.get('year')` returns `'1'`
- String '1' is truthy
- Filter is applied

---

## Form Validation Flow

### 1. Form Instantiation
```python
form = UserForm(request.POST)
```

### 2. is_valid() Call
```python
if form.is_valid():
```

**Internally, Django**:
1. Calls `full_clean()`
2. Validates each field's type and constraints
3. Calls field-specific `clean_<fieldname>()` methods
4. Calls form-level `clean()` method
5. Populates `cleaned_data` dictionary

### 3. Access Cleaned Data
```python
username = form.cleaned_data.get('username')
```

### 4. Handle Errors
```python
if not form.is_valid():
    print(form.errors)  # Dictionary of field: [error_messages]
```

---

## Validation Order

For each field:
1. **Type Validation**: Is it the right type? (CharField, EmailField, etc.)
2. **Required Validation**: Is value provided if required=True?
3. **Widget Validation**: Does widget process input correctly?
4. **Field Constraints**: Max length, choices, etc.
5. **Custom clean_<field>()**: Field-specific validation
6. **Form-level clean()**: Cross-field validation

---

## Best Practices Used

### 1. Bootstrap Integration
All forms use Bootstrap classes for consistent styling:
- `form-control`: Text inputs, file inputs, date inputs
- `form-select`: Dropdown selects

### 2. Placeholder Text
Every input has descriptive placeholder:
```python
'placeholder': 'Enter phone number'
```

### 3. HTML5 Input Types
- Email: `widget=forms.EmailInput`
- Date: `attrs={'type': 'date'}`
- Password: `widget=forms.PasswordInput`
- File: `attrs={'accept': 'image/*'}`

### 4. Help Text
Provides context for complex fields:
```python
help_text='Select your enrollment date'
```

### 5. Custom Validation
Field-specific validation methods:
- `clean_username()`: Username length
- `clean_Phone()`: Phone number length
- `clean_enrollment_date()`: No future dates

### 6. Required Field Control
Explicit required=True/False:
```python
enrollment_date = forms.DateField(required=True, ...)
```

---

## Common Validation Errors

### UserForm Errors
```python
{
    'username': ['Username must be at least 4 characters long'],
    'email': ['Enter a valid email address'],
}
```

### ProfileForm Errors
```python
{
    'Phone': ['Phone number must be at least 10 characters long'],
    'enrollment_date': ['Enrollment date cannot be in the future.'],
    'Profile_Pic': ['Upload a valid image.'],
}
```

---

## Security Considerations

1. **Password Widget**: Uses PasswordInput to hide password
2. **File Upload**: Restricts to images with `accept='image/*'`
3. **CSRF Protection**: Django automatically adds CSRF tokens to forms
4. **Input Sanitization**: Django automatically escapes HTML in form inputs
5. **SQL Injection**: Using ModelForm with ORM prevents SQL injection

---

## Accessibility Features

1. **Labels**: Automatically generated from field names
2. **Placeholders**: Guide users on expected input
3. **Help Text**: Additional context for complex fields
4. **Error Messages**: Clear, user-friendly validation errors
5. **HTML5 Validation**: Browser-level validation (email, date, file types)

---

## Future Enhancements

1. Add password confirmation field to UserForm
2. Add password strength validator
3. Add real-time validation with JavaScript
4. Add file size validation for Profile_Pic
5. Add regex validation for phone numbers
6. Add unique student_id validation
7. Make enrollment_date default to today
8. Add CAPTCHA for registration forms
9. Add terms and conditions checkbox

---

## Related Files
- **models.py**: Defines models that forms are based on
- **views.py**: Uses forms for data validation and processing
- **templates/**: Renders forms in HTML
