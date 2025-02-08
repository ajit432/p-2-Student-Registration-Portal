from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Profile_Data(models.Model):
    username=models.ForeignKey(User, on_delete=models.CASCADE)
    Phone =models.CharField( max_length=50)
    Addresh =models.CharField( max_length=50)
    Profile_Pic=models.ImageField( upload_to='Profile_photo')


    def __str__(self):
        return self.username.username