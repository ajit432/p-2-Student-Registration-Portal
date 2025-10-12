from django.urls import path
from .views import *

urlpatterns = [
    path('', home, name="home"),
    path('user_register/', user_register, name="user_register"),
    path('user_login/', user_login, name="user_login"),
    path('user_logout/', user_logout, name="user_logout"),

    path('Change_password/', Change_password, name="Change_password"),
    # forget password========
    path('getusername/', getusername, name="getusername"),
    path('validationotp/', validationotp, name="validationotp"),
    path('newpassword/', newpassword, name="newpassword"),

    # login with otp =========================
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
