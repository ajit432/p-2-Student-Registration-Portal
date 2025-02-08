from django.urls import path
from .views import *
urlpatterns = [
    path('',home,name="home"),
    path('user_register/',user_register,name="user_register"),
    path('user_login/',user_login,name="user_login"),
    path('user_logout/',user_logout,name="user_logout"),

    path('Change_password/',Change_password,name="Change_password"),
    # forget password========
    path('getusername/',getusername,name="getusername"),
    path('validationotp/',validationotp,name="validationotp"),
    path('newpassword/',newpassword,name="newpassword"),


    # login eith otp =========================
    path('login_with_otp/',login_with_otp,name="login_with_otp"),
    path('login_with_otp_validation/',login_with_otp_validation,name="login_with_otp_validation"),
    path('edit_profile/',edit_profile,name="edit_profile"),
]
