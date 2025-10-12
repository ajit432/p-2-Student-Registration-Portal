from django import forms
from .models import *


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

    def clean_username(self):
        name = self.cleaned_data.get('username')
        if len(name) > 3:
            return name
        raise forms.ValidationError("Username must be at least 4 characters long")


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

    def clean_Phone(self):
        phone = self.cleaned_data.get('Phone')
        if len(phone) > 9:
            return phone
        raise forms.ValidationError("Phone number must be at least 10 characters long")
    
    def clean_enrollment_date(self):
        enrollment_date = self.cleaned_data.get('enrollment_date')
        if enrollment_date:
            from django.utils import timezone
            today = timezone.now().date()
            if enrollment_date > today:
                raise forms.ValidationError("Enrollment date cannot be in the future.")
        return enrollment_date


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


class StudentFilterForm(forms.Form):
    year = forms.ChoiceField(choices=[('', 'All Years')] + YEAR_CHOICES, required=False, widget=forms.Select(attrs={'class': 'form-select'}))
    branch = forms.ChoiceField(choices=[('', 'All Branches')] + BRANCH_CHOICES, required=False, widget=forms.Select(attrs={'class': 'form-select'}))
    class_section = forms.ChoiceField(choices=[('', 'All Sections')] + CLASS_CHOICES, required=False, widget=forms.Select(attrs={'class': 'form-select'}))
    search = forms.CharField(max_length=100, required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Search by name or student ID'}))