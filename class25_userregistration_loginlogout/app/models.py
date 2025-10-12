from django.db import models
from django.contrib.auth.models import User
# Create your models here.

YEAR_CHOICES = [
    ('1', 'First Year'),
    ('2', 'Second Year'),
    ('3', 'Third Year'),
    ('4', 'Fourth Year'),
]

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

CLASS_CHOICES = [
    ('A', 'Section A'),
    ('B', 'Section B'),
    ('C', 'Section C'),
    ('D', 'Section D'),
]

USER_ROLE_CHOICES = [
    ('student', 'Student'),
    ('admin', 'Student Admin'),
    ('super_admin', 'Super Admin'),
]

class Profile_Data(models.Model):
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
    
    def __str__(self):
        return self.username.username
    
    def get_full_name(self):
        return f"{self.username.first_name} {self.username.last_name}"
    
    def is_student_admin(self):
        return self.role == 'admin' or self.role == 'super_admin'