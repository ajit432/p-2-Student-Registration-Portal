from django import forms
from .models import *



class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields =['first_name','last_name','email','username','password']
        help_texts={'username':''}

    
    def clean_username(self):#validators for model form 
        name=self.cleaned_data.get('username')
        if len(name)>3:#if username length is less than 3 char then it doesnot save 
            return name
        return None
    



class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile_Data
        exclude =['username']



    def clean_Phone(self):#validators for model form  
        phone=self.cleaned_data.get('Phone')
        if len(phone)>9:
            return phone
        return None