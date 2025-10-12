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


# Create your views here.


def home(request):
    """Home page view with error handling"""
    try:
        un = request.session.get('username')
        if un:
            try:
                UO = User.objects.get(username=un)
                PO = Profile_Data.objects.get(username=UO)
                d = {'UO': UO, 'PO': PO}
                return render(request, 'home.html', d)
            except (User.DoesNotExist, Profile_Data.DoesNotExist):
                # Clear invalid session data
                request.session.flush()
                messages.warning(request, 'Your session has expired. Please login again.')
                return render(request, 'home.html')
        return render(request, 'home.html')
    except Exception as e:
        messages.error(request, 'An unexpected error occurred. Please try again.')
        return render(request, 'home.html')



def user_register(request):
    """User registration view with improved error handling"""
    try:
        EUFO = UserForm()
        EPFO = ProfileForm()
        d = {'EUFO': EUFO, 'EPFO': EPFO}
        
        if request.method == "POST":
            UFDO = UserForm(request.POST)
            PFDO = ProfileForm(request.POST, request.FILES)
            
            if UFDO.is_valid() and PFDO.is_valid():
                try:
                    # Check if username already exists
                    if User.objects.filter(username=UFDO.cleaned_data.get('username')).exists():
                        messages.error(request, 'Username already exists. Please choose a different username.')
                        d['EUFO'] = UFDO
                        d['EPFO'] = PFDO
                        return render(request, 'user_register.html', d)
                    
                    # Check if email already exists
                    if User.objects.filter(email=UFDO.cleaned_data.get('email')).exists():
                        messages.error(request, 'Email already registered. Please use a different email or login.')
                        d['EUFO'] = UFDO
                        d['EPFO'] = PFDO
                        return render(request, 'user_register.html', d)
                    
                    # Save user
                    pw = UFDO.cleaned_data.get('password')
                    MUFDO = UFDO.save(commit=False)
                    MUFDO.set_password(pw)
                    MUFDO.save()

                    # Save profile
                    MPFDO = PFDO.save(commit=False)
                    MPFDO.username = MUFDO
                    MPFDO.role = 'student'  # Set default role to student
                    # enrollment_date is now handled by the form
                    MPFDO.save()

                    # Send welcome email (commented for development)
                    message = f"Hello {MUFDO.first_name}!\n\nThank you for registering with StudyHub.\nYour account has been created successfully.\n\nBest regards,\nStudyHub Team"
                    email = UFDO.cleaned_data.get('email')
                    
                    # Uncomment for production:
                    # try:
                    #     send_mail(
                    #         'Welcome to StudyHub - Registration Successful',
                    #         message,
                    #         'noreply@studyhub.com',
                    #         [email],
                    #         fail_silently=False
                    #     )
                    # except Exception as e:
                    #     print(f"Email sending failed: {e}")
                    
                    messages.success(request, f'Registration successful! Welcome to StudyHub, {MUFDO.first_name}!')
                    return HttpResponseRedirect(reverse('user_login'))
                    
                except Exception as e:
                    messages.error(request, 'Registration failed. Please try again.')
                    d['EUFO'] = UFDO
                    d['EPFO'] = PFDO
                    return render(request, 'user_register.html', d)
            else:
                # Form validation errors
                error_messages = []
                for field, errors in UFDO.errors.items():
                    for error in errors:
                        error_messages.append(f"{field.title()}: {error}")
                for field, errors in PFDO.errors.items():
                    for error in errors:
                        error_messages.append(f"{field.title()}: {error}")
                
                if error_messages:
                    messages.error(request, "Please correct the following errors: " + "; ".join(error_messages))
                
                d['EUFO'] = UFDO
                d['EPFO'] = PFDO
                return render(request, 'user_register.html', d)
        
        return render(request, 'user_register.html', d)
        
    except Exception as e:
        messages.error(request, 'An unexpected error occurred during registration. Please try again.')
        return render(request, 'user_register.html', {'EUFO': UserForm(), 'EPFO': ProfileForm()}) 




def user_login(request):
    """User login view with improved error handling"""
    try:
        if request.method == "POST":
            Un = request.POST.get('username', '').strip()
            Pw = request.POST.get('Password', '')

            if not Un or not Pw:
                messages.error(request, 'Please enter both username and password.')
                return render(request, 'user_login.html')

            try:
                # Check if user exists
                user_exists = User.objects.filter(username=Un).exists()
                if not user_exists:
                    messages.error(request, 'Invalid username or password.')
                    return render(request, 'user_login.html')

                AUO = authenticate(username=Un, password=Pw)
                if AUO:
                    if AUO.is_active:
                        login(request, AUO)
                        request.session['username'] = Un
                        
                        # Check if user has profile
                        try:
                            profile = Profile_Data.objects.get(username=AUO)
                            if profile.is_student_admin():
                                messages.success(request, f'Welcome back, {AUO.first_name}! You have admin privileges.')
                            else:
                                messages.success(request, f'Welcome back, {AUO.first_name}!')
                        except Profile_Data.DoesNotExist:
                            messages.warning(request, 'Please complete your profile setup.')
                        
                        # Redirect to next page if specified, otherwise home
                        next_page = request.GET.get('next', reverse('home'))
                        return HttpResponseRedirect(next_page)
                    else:
                        messages.error(request, 'Your account is disabled. Please contact administrator.')
                        return render(request, 'user_login.html')
                else:
                    messages.error(request, 'Invalid username or password.')
                    return render(request, 'user_login.html')
                    
            except Exception as e:
                messages.error(request, 'Login failed. Please try again.')
                return render(request, 'user_login.html')
                
        return render(request, 'user_login.html')
        
    except Exception as e:
        messages.error(request, 'An unexpected error occurred. Please try again.')
        return render(request, 'user_login.html')


@login_required
def user_logout(request):
    """User logout view with improved handling"""
    try:
        user_name = request.user.first_name or request.user.username
        logout(request)
        messages.info(request, f'Goodbye {user_name}! You have been logged out successfully.')
        return HttpResponseRedirect(reverse('home'))
    except Exception as e:
        logout(request)  # Force logout even if there's an error
        messages.error(request, 'Logout completed with some issues.')
        return HttpResponseRedirect(reverse('home'))


def Change_password(request):
    un= request.session.get('username')
    Uo=User.objects.get(username=un)
    if request.method=="POST":
        pw=request.POST.get('Password')
        # Uo.password =pw
        Uo.set_password(pw)
        Uo.save()
        return  HttpResponseRedirect(reverse('home'))
    return render(request,'Change_password.html')




# forget passsoed==
def getusername(request):
    if request.method =="POST":
            un=request.POST.get('username')
            UO=User.objects.get(username=un)
            if UO:
                otp = random.randint(1000,9999)
                # send_mail(
                #     'ForgetPassword',

                # )
                print(otp)
                request.session['username']=un
                request.session['otp']=otp 
                return HttpResponseRedirect(reverse('validationotp'))
            return HttpResponse('User Not Found')
    return render(request,'getusername.html')


def validationotp(request):
    if request.method == "POST":
        uotp =request.POST.get('otp')
        gotp =request.session.get('otp')
        if int(uotp) == gotp:
            return HttpResponseRedirect(reverse('newpassword'))
        return HttpResponse('Invalid OTP')
    return render(request,'validationotp.html')


def newpassword(request):
    un= request.session.get('username')
    Uo=User.objects.get(username=un)
    if request.method=="POST":
        pw=request.POST.get('Password')
        cpw=request.POST.get('CPassword')
        if pw == cpw:
            # Uo.password =pw
            Uo.set_password(pw)
            Uo.save()
            return  HttpResponseRedirect(reverse('user_login'))
        return HttpResponse("Password Doesnot Matching")
    return render(request,'newpassword.html')


# login with otp ==================================

def login_with_otp(request):
    if request.method == "POST":
        un =request.POST.get('username')
        UO=User.objects.get(username=un)
        if UO:
            otp = random.randint(1000,9999)
            # send_mail(
            #     'ForgetPassword',

            # )
            print(otp)
            request.session['username']=un
            request.session['otp']=otp
            return HttpResponseRedirect(reverse('login_with_otp_validation'))
        return HttpResponse('User Not Found')
    return render(request,'login_with_otp.html')

def login_with_otp_validation(request):
    if request.method == "POST":
        uotp =request.POST.get('otp')
        gotp =request.session.get('otp')
        un =request.session.get('username')
        if int(uotp) == gotp:
            UO=User.objects.get(username=un)
            login(request,UO) 
            # request.session['username']=Un
            return HttpResponseRedirect(reverse('home'))
        else:
            return HttpResponse('Invalid Cresdentials')
            
    return render(request,'login_with_otp_validation.html')



# edit profil =============================

def edit_profile(request):
    un=request.session.get('username')
    UO=User.objects.get(username =un)
    PO=Profile_Data.objects.get(username =UO)
    d={'UO':UO,'PO':PO}




    if request.method == "POST":
        un=request.session.get('username')
        UO=User.objects.get(username = un)
        PO=Profile_Data.objects.get(username =UO)



        First_Name =request.POST.get('edit_firstname')
        Lastt_Name =request.POST.get('edit_lastname')
        Email =request.POST.get('edit_email')
        Phone =request.POST.get('edit_phone')
        Addresh =request.POST.get('edit_addresh')

        
        UO.first_name=First_Name
        UO.last_name=Lastt_Name
        UO.email=Email
        PO.Phone=Phone
        PO.Addresh=Addresh
        UO.save()
        PO.save()
        return HttpResponseRedirect(reverse('home'))


    return render(request,'edit_profile.html',d)


# Student Admin Views
def is_student_admin(user):
    """Check if user is a student admin"""
    try:
        profile = Profile_Data.objects.get(username=user)
        return profile.is_student_admin()
    except Profile_Data.DoesNotExist:
        return False

@login_required
def student_admin(request):
    """Student Admin Dashboard"""
    if not is_student_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return HttpResponseRedirect(reverse('home'))
    
    try:
        # Get filter form
        filter_form = StudentFilterForm(request.GET or None)
        
        # Base queryset
        students = Profile_Data.objects.filter(role='student').select_related('username')
        
        # Apply filters
        if filter_form.is_valid():
            if filter_form.cleaned_data.get('year'):
                students = students.filter(year=filter_form.cleaned_data['year'])
            
            if filter_form.cleaned_data.get('branch'):
                students = students.filter(branch=filter_form.cleaned_data['branch'])
            
            if filter_form.cleaned_data.get('class_section'):
                students = students.filter(class_section=filter_form.cleaned_data['class_section'])
            
            if filter_form.cleaned_data.get('search'):
                search_term = filter_form.cleaned_data['search']
                students = students.filter(
                    Q(username__first_name__icontains=search_term) |
                    Q(username__last_name__icontains=search_term) |
                    Q(username__username__icontains=search_term) |
                    Q(student_id__icontains=search_term)
                )
        
        # Get statistics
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
        
        # Branch-wise statistics
        branch_stats = Profile_Data.objects.filter(role='student').values('branch').annotate(
            count=Count('id')
        ).order_by('-count')
        
        # Year-wise statistics
        year_stats = Profile_Data.objects.filter(role='student').values('year').annotate(
            count=Count('id')
        ).order_by('year')
        
        # Pagination
        paginator = Paginator(students, 12)  # Show 12 students per page
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        context = {
            'filter_form': filter_form,
            'students': page_obj,
            'stats': stats,
            'branch_stats': branch_stats,
            'year_stats': year_stats,
            'total_filtered': students.count(),
        }
        
        return render(request, 'student_admin/dashboard.html', context)
        
    except Exception as e:
        messages.error(request, f'An error occurred: {str(e)}')
        return HttpResponseRedirect(reverse('home'))


@login_required
def student_detail(request, student_id):
    """View detailed information about a specific student"""
    if not is_student_admin(request.user):
        messages.error(request, 'You do not have permission to access this page.')
        return HttpResponseRedirect(reverse('home'))
    
    try:
        student = get_object_or_404(Profile_Data, id=student_id, role='student')
        
        context = {
            'student': student,
        }
        
        return render(request, 'student_admin/student_detail.html', context)
        
    except Exception as e:
        messages.error(request, f'An error occurred: {str(e)}')
        return HttpResponseRedirect(reverse('student_admin'))


@login_required
def export_students(request):
    """Export students data as JSON or CSV"""
    if not is_student_admin(request.user):
        return JsonResponse({'error': 'Permission denied'}, status=403)
    
    try:
        format_type = request.GET.get('format', 'json')
        
        # Get filtered students
        filter_form = StudentFilterForm(request.GET or None)
        students = Profile_Data.objects.filter(role='student').select_related('username')
        
        if filter_form.is_valid():
            if filter_form.cleaned_data.get('year'):
                students = students.filter(year=filter_form.cleaned_data['year'])
            if filter_form.cleaned_data.get('branch'):
                students = students.filter(branch=filter_form.cleaned_data['branch'])
            if filter_form.cleaned_data.get('class_section'):
                students = students.filter(class_section=filter_form.cleaned_data['class_section'])
        
        # Prepare data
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
        else:
            return JsonResponse({
                'students': students_data,
                'total': len(students_data)
            })
            
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


# Enhanced error handling for existing views
def collegeadmin_register(request):
    """College Admin Registration view"""
    try:
        EUFO = UserForm()
        EAFO = AdminForm()
        d = {'EUFO': EUFO, 'EAFO': EAFO}
        
        if request.method == "POST":
            UFDO = UserForm(request.POST)
            AFDO = AdminForm(request.POST, request.FILES)
            
            if UFDO.is_valid() and AFDO.is_valid():
                try:
                    # Check if username already exists
                    if User.objects.filter(username=UFDO.cleaned_data.get('username')).exists():
                        messages.error(request, 'Username already exists. Please choose a different username.')
                        d['EUFO'] = UFDO
                        d['EAFO'] = AFDO
                        return render(request, 'collegeadmin_register.html', d)
                    
                    # Check if email already exists
                    if User.objects.filter(email=UFDO.cleaned_data.get('email')).exists():
                        messages.error(request, 'Email already registered. Please use a different email or login.')
                        d['EUFO'] = UFDO
                        d['EAFO'] = AFDO
                        return render(request, 'collegeadmin_register.html', d)
                    
                    # Save user
                    pw = UFDO.cleaned_data.get('password')
                    MUFDO = UFDO.save(commit=False)
                    MUFDO.set_password(pw)
                    MUFDO.save()

                    # Save profile with admin role
                    MAFDO = AFDO.save(commit=False)
                    MAFDO.username = MUFDO
                    MAFDO.role = 'admin'  # Set role to admin
                    MAFDO.save()

                    messages.success(request, f'Admin registration successful! Welcome, {MUFDO.first_name}!')
                    return HttpResponseRedirect(reverse('collegeadmin_home'))
                    
                except Exception as e:
                    messages.error(request, 'Admin registration failed. Please try again.')
                    d['EUFO'] = UFDO
                    d['EAFO'] = AFDO
                    return render(request, 'collegeadmin_register.html', d)
            else:
                # Form validation errors
                error_messages = []
                for field, errors in UFDO.errors.items():
                    for error in errors:
                        error_messages.append(f"{field.title()}: {error}")
                for field, errors in AFDO.errors.items():
                    for error in errors:
                        error_messages.append(f"{field.title()}: {error}")
                
                if error_messages:
                    messages.error(request, "Please correct the following errors: " + "; ".join(error_messages))
                
                d['EUFO'] = UFDO
                d['EAFO'] = AFDO
                return render(request, 'collegeadmin_register.html', d)
        
        return render(request, 'collegeadmin_register.html', d)
        
    except Exception as e:
        messages.error(request, 'An unexpected error occurred during admin registration. Please try again.')
        return render(request, 'collegeadmin_register.html', {'EUFO': UserForm(), 'EAFO': AdminForm()})


def collegeadmin_home(request):
    """College Admin Home/Dashboard"""
    try:
        # Get filter form
        filter_form = StudentFilterForm(request.GET or None)
        
        # Base queryset for students
        students = Profile_Data.objects.filter(role='student').select_related('username')
        
        # Apply filters
        if filter_form.is_valid():
            if filter_form.cleaned_data.get('year'):
                students = students.filter(year=filter_form.cleaned_data['year'])
            
            if filter_form.cleaned_data.get('branch'):
                students = students.filter(branch=filter_form.cleaned_data['branch'])
            
            if filter_form.cleaned_data.get('class_section'):
                students = students.filter(class_section=filter_form.cleaned_data['class_section'])
            
            if filter_form.cleaned_data.get('search'):
                search_term = filter_form.cleaned_data['search']
                students = students.filter(
                    Q(username__first_name__icontains=search_term) |
                    Q(username__last_name__icontains=search_term) |
                    Q(username__username__icontains=search_term) |
                    Q(student_id__icontains=search_term)
                )
        
        # Get statistics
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
        
        # Branch-wise statistics
        branch_stats = Profile_Data.objects.filter(role='student').values('branch').annotate(
            count=Count('id')
        ).order_by('-count')
        
        # Year-wise statistics
        year_stats = Profile_Data.objects.filter(role='student').values('year').annotate(
            count=Count('id')
        ).order_by('year')
        
        # Pagination
        paginator = Paginator(students, 12)  # Show 12 students per page
        page_number = request.GET.get('page')
        page_obj = paginator.get_page(page_number)
        
        context = {
            'filter_form': filter_form,
            'students': page_obj,
            'stats': stats,
            'branch_stats': branch_stats,
            'year_stats': year_stats,
            'total_filtered': students.count(),
        }
        
        return render(request, 'collegeadmin_home.html', context)
        
    except Exception as e:
        messages.error(request, f'An error occurred: {str(e)}')
        return HttpResponseRedirect(reverse('home'))


def safe_view_wrapper(view_func):
    """Decorator to add error handling to views"""
    def wrapper(request, *args, **kwargs):
        try:
            return view_func(request, *args, **kwargs)
        except Exception as e:
            messages.error(request, f'An unexpected error occurred. Please try again.')
            return HttpResponseRedirect(reverse('home'))
    return wrapper
