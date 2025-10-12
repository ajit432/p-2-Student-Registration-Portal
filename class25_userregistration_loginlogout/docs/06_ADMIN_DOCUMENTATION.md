# Admin Documentation - app/admin.py

## Overview
This file registers models with Django's admin panel, allowing administrators to manage data through a web interface.

**File**: `app/admin.py`

---

## Code
```python
from django.contrib import admin
from .models import *

# Register your models here.
admin.site.register(Profile_Data)
```

---

## Dependencies

### django.contrib.admin
```python
from django.contrib import admin
```

**Purpose**: Import Django admin module  
**Provides**: 
- `admin.site` - The admin site instance
- `admin.ModelAdmin` - Base class for customizing admin
- Various decorators and utilities

---

### Models Import
```python
from .models import *
```

**Imports**: 
- `Profile_Data` model
- `User` model (from Django)
- Choice constants (YEAR_CHOICES, BRANCH_CHOICES, etc.)

---

## Model Registration

### Basic Registration
```python
admin.site.register(Profile_Data)
```

**Purpose**: Registers `Profile_Data` model with admin panel  
**Effect**: Creates CRUD interface for Profile_Data in admin

---

## Admin Panel Access

### URL
```
http://127.0.0.1:8000/admin/
```

### Creating Superuser
```bash
python manage.py createsuperuser
```

**Prompts**:
```
Username: admin
Email: admin@example.com
Password: ********
Password (again): ********
```

### Login
1. Navigate to `/admin/`
2. Enter superuser credentials
3. Access admin dashboard

---

## Default Admin Interface

With basic registration, Django provides:

### List View
- Table of all Profile_Data entries
- Shows `__str__` method output (username)
- Pagination (100 items per page by default)
- Search box
- Filters panel

### Detail View
- Form to edit all fields
- Save, Delete, Save and continue editing buttons
- Field validation

### Add View
- Form to create new Profile_Data
- All fields with appropriate widgets
- Validation on save

---

## Available Operations

### CRUD Operations

#### Create
- Click "Add Profile Data"
- Fill form with user data
- Select associated User
- Upload profile picture
- Save

#### Read
- View list of all profiles
- Click on individual profile to see details
- See all field values

#### Update
- Click on profile to edit
- Modify field values
- Click "Save"

#### Delete
- Select profiles using checkboxes
- Choose "Delete selected profile datas" from action dropdown
- Confirm deletion
- OR click individual profile and use "Delete" button

---

## Enhanced Admin Configuration

### Custom ModelAdmin

While not implemented in the current code, here's how to customize:

```python
from django.contrib import admin
from .models import Profile_Data

class ProfileDataAdmin(admin.ModelAdmin):
    # Customize list display
    list_display = ('username', 'role', 'student_id', 'year', 'branch', 'Phone')
    
    # Add filters
    list_filter = ('role', 'year', 'branch', 'class_section')
    
    # Add search
    search_fields = ('username__username', 'username__first_name', 'username__last_name', 'student_id', 'Phone')
    
    # Organize fields into sections
    fieldsets = (
        ('User Information', {
            'fields': ('username', 'role')
        }),
        ('Contact Information', {
            'fields': ('Phone', 'Addresh', 'Profile_Pic')
        }),
        ('Academic Information', {
            'fields': ('student_id', 'year', 'branch', 'class_section', 'enrollment_date'),
            'classes': ('collapse',)  # Collapsible section
        }),
    )
    
    # Read-only fields
    readonly_fields = ('enrollment_date',)
    
    # Default ordering
    ordering = ('-id',)
    
    # Items per page
    list_per_page = 25

admin.site.register(Profile_Data, ProfileDataAdmin)
```

---

## ModelAdmin Customization Options

### list_display
```python
list_display = ('username', 'role', 'student_id', 'year', 'branch', 'Phone')
```

**Purpose**: Columns shown in list view  
**Default**: Only `__str__()` method  
**Benefits**: See multiple fields at once

**Can Include**:
- Model fields
- Foreign key fields: `'username__email'`
- Custom methods:
```python
def student_name(self, obj):
    return obj.get_full_name()
student_name.short_description = 'Full Name'
```

---

### list_filter
```python
list_filter = ('role', 'year', 'branch', 'class_section')
```

**Purpose**: Add filter sidebar  
**Effect**: Filter records by field values  
**Useful For**: Quick filtering by category

**Filter Types**:
- Simple field filters (CharField, IntegerField)
- Date filters (DateField, DateTimeField)
- Related field filters (ForeignKey)
- Custom filters

---

### search_fields
```python
search_fields = ('username__username', 'username__first_name', 'username__last_name', 'student_id', 'Phone')
```

**Purpose**: Enable search box  
**Syntax**: 
- `'field'` - Searches in field
- `'fk__field'` - Searches in related model field
- `'^field'` - Starts with
- `'=field'` - Exact match

**Example Search**:
```
Search: "john"
Finds: 
- username: "john_doe"
- first_name: "John"
- last_name: "Johnson"
```

---

### fieldsets
```python
fieldsets = (
    ('Section Name', {
        'fields': ('field1', 'field2'),
        'classes': ('collapse',)  # Optional
    }),
)
```

**Purpose**: Organize fields into sections  
**Benefits**: Better UX for large forms

**Options**:
- `fields`: List of field names
- `classes`: CSS classes ('collapse', 'wide')
- `description`: Section description text

---

### readonly_fields
```python
readonly_fields = ('enrollment_date', 'created_at')
```

**Purpose**: Make fields read-only in admin  
**Use Case**: Prevent editing critical fields

---

### ordering
```python
ordering = ('-id',)  # Descending by ID
# or
ordering = ('username__username',)  # Ascending by username
```

**Purpose**: Default sort order in list view  
**Syntax**: 
- `'field'` - Ascending
- `'-field'` - Descending

---

### list_per_page
```python
list_per_page = 25
```

**Purpose**: Number of items per page  
**Default**: 100  
**Effect**: Controls pagination

---

### list_editable
```python
list_editable = ('year', 'branch', 'class_section')
```

**Purpose**: Edit fields directly in list view  
**Requirement**: Field must be in `list_display`  
**Benefit**: Quick bulk editing

---

### actions
```python
actions = ['make_admin', 'make_student']

def make_admin(self, request, queryset):
    queryset.update(role='admin')
make_admin.short_description = "Mark selected as admin"

def make_student(self, request, queryset):
    queryset.update(role='student')
make_student.short_description = "Mark selected as student"
```

**Purpose**: Custom bulk actions  
**Usage**: Select items, choose action from dropdown

---

## Admin Site Customization

### Site Header and Title
```python
# In admin.py
from django.contrib import admin

admin.site.site_header = "StudyHub Administration"
admin.site.site_title = "StudyHub Admin Portal"
admin.site.index_title = "Welcome to StudyHub Admin"
```

**Changes**:
- **site_header**: Top header text
- **site_title**: Browser title
- **index_title**: Dashboard title

---

## Inline Models

### Use Case
Edit related models on the same page.

### Example
```python
from django.contrib import admin
from django.contrib.auth.models import User
from .models import Profile_Data

class ProfileDataInline(admin.StackedInline):
    model = Profile_Data
    can_delete = False
    verbose_name_plural = 'Profile'

class UserAdmin(admin.ModelAdmin):
    inlines = (ProfileDataInline,)

# Unregister default User admin
admin.site.unregister(User)
# Register custom User admin
admin.site.register(User, UserAdmin)
```

**Effect**: Edit Profile_Data when editing User

**Inline Types**:
- `StackedInline`: Fields stacked vertically
- `TabularInline`: Fields in table format

---

## Current Admin Features

With `admin.site.register(Profile_Data)`:

### ✅ Available Features
1. **List View**: View all profiles
2. **Search**: Search by any field (limited)
3. **Add**: Create new profiles
4. **Edit**: Update existing profiles
5. **Delete**: Remove profiles (with CASCADE)
6. **Filter**: Basic filtering
7. **Pagination**: Automatic pagination
8. **Permissions**: Respects Django permissions

### ❌ Missing Features (Could Be Added)
1. Custom list columns
2. Advanced filtering
3. Bulk actions
4. Field grouping
5. Read-only fields
6. Custom validation
7. Inline editing
8. Export functionality

---

## Admin Permissions

### Default Permissions
For each model, Django creates:
- **Add**: Can create new records
- **Change**: Can edit existing records
- **Delete**: Can delete records
- **View**: Can view records

### Checking Permissions
```python
user.has_perm('app.add_profile_data')      # Can add
user.has_perm('app.change_profile_data')   # Can edit
user.has_perm('app.delete_profile_data')   # Can delete
user.has_perm('app.view_profile_data')     # Can view
```

### Granting Permissions
In admin panel:
1. Go to Users
2. Select user
3. Scroll to "User permissions"
4. Add specific permissions
5. Or check "Staff status" + add permissions

---

## User Model in Admin

Django's User model is automatically registered by `django.contrib.auth`.

### Accessing User Admin
1. Login to admin panel
2. Click "Users" under "Authentication and Authorization"

### User Fields in Admin
- Username
- Password (hashed, not visible)
- First name
- Last name
- Email
- Staff status
- Active status
- Superuser status
- Groups
- User permissions
- Last login
- Date joined

### Creating Users
1. Click "Add User"
2. Enter username and password
3. Click "Save"
4. Add additional information
5. Set permissions

---

## Best Practices

### 1. Meaningful String Representation
```python
# In models.py
def __str__(self):
    return f"{self.username.username} - {self.get_full_name()}"
```
Shows useful info in admin list.

### 2. Use list_display
Show most important fields in list view.

### 3. Add list_filter
Make filtering easy for common fields.

### 4. Enable search_fields
Allow quick searching.

### 5. Use fieldsets
Organize large forms into logical sections.

### 6. Set readonly_fields
Protect important fields from accidental changes.

### 7. Custom Actions
Add bulk operations for common tasks.

### 8. Add Help Text
```python
# In models.py
Phone = models.CharField(max_length=50, help_text="Enter 10-digit phone number")
```

---

## Admin Dashboard

### Default Sections
When logged in:
- **AUTHENTICATION AND AUTHORIZATION**
  - Groups
  - Users
- **APP**
  - Profile Datas

### Customizing Dashboard
Can add custom views, statistics, charts, etc.

---

## Security Considerations

### 1. Superuser Access
- Only trusted individuals
- Strong passwords
- Regular audits

### 2. Staff Status
```python
user.is_staff = True  # Required for admin access
```

### 3. Permissions
- Grant only necessary permissions
- Use groups for role-based access
- Regular permission reviews

### 4. Admin URL
For production, change admin URL:
```python
# In urls.py
urlpatterns = [
    path('secure-admin-panel/', admin.site.urls),  # Instead of 'admin/'
]
```

---

## Admin Features Not Used

Django admin provides many features not in basic registration:

1. **Custom forms**: Use custom form classes
2. **Validation**: Add custom validation logic
3. **Save hooks**: Override save_model()
4. **Delete hooks**: Override delete_model()
5. **Filters**: Custom filter classes
6. **Actions**: Bulk operations
7. **Inlines**: Edit related objects
8. **Autocomplete**: For foreign keys
9. **Prepopulated fields**: Auto-fill based on other fields
10. **Date hierarchy**: Navigate by date

---

## Debugging Admin Issues

### Common Issues

#### 1. "Table doesn't exist"
**Solution**: Run migrations
```bash
python manage.py migrate
```

#### 2. "No module named 'app'"
**Solution**: Check INSTALLED_APPS in settings.py

#### 3. "Permission denied"
**Solution**: 
- Ensure user has `is_staff = True`
- Check user permissions

#### 4. "CSRF verification failed"
**Solution**: Check CsrfViewMiddleware is enabled

---

## Related Files
- **models.py**: Defines Profile_Data model
- **settings.py**: Configures admin in INSTALLED_APPS
- **urls.py**: Maps admin URL pattern
- **forms.py**: Can be used for custom admin forms

---

## Future Enhancements

### Recommended Improvements
1. Add custom `ProfileDataAdmin` class
2. Configure `list_display` with useful fields
3. Add filters for role, year, branch
4. Enable search by name and student ID
5. Group fields with fieldsets
6. Add custom actions (e.g., "Export to CSV")
7. Add inline editing for common fields
8. Customize site header/title
9. Add data export functionality
10. Add data import functionality

### Example Enhancement
```python
@admin.register(Profile_Data)
class ProfileDataAdmin(admin.ModelAdmin):
    list_display = ('username', 'get_full_name', 'role', 'student_id', 'year', 'branch', 'Phone')
    list_filter = ('role', 'year', 'branch', 'class_section', 'enrollment_date')
    search_fields = ('username__username', 'username__first_name', 'username__last_name', 'student_id')
    readonly_fields = ('enrollment_date',)
    
    fieldsets = (
        ('User Account', {'fields': ('username', 'role')}),
        ('Personal Information', {'fields': ('Phone', 'Addresh', 'Profile_Pic')}),
        ('Academic Details', {
            'fields': ('student_id', 'year', 'branch', 'class_section', 'enrollment_date'),
            'classes': ('collapse',)
        }),
    )
    
    def get_full_name(self, obj):
        return obj.get_full_name()
    get_full_name.short_description = 'Full Name'
    
    actions = ['export_as_csv']
    
    def export_as_csv(self, request, queryset):
        # Export logic here
        pass
    export_as_csv.short_description = "Export selected as CSV"
```

This would provide a much more user-friendly admin experience!
