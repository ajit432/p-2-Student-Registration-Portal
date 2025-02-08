from django.shortcuts import render
from .forms import *
from django.http import HttpResponse,HttpResponseRedirect
from django.core.mail import send_mail
from django.contrib.auth import login,logout,authenticate
from django.urls import reverse
from django.contrib.auth.decorators import login_required
import random


# Create your views here.


def home(request):
    un = request.session.get('username')
    if un:
        UO = User.objects.get(username=un)
        PO=Profile_Data.objects.get(username=UO)
        d = {'UO': UO,'PO':PO}
        return render(request, 'home.html', d)
    return render(request,'home.html')



def user_register(request):
    EUFO = UserForm()
    EPFO=ProfileForm()
    d={'EUFO':EUFO,'EPFO':EPFO}
    if request.method =="POST" and request.FILES:
        UFDO =UserForm(request.POST)
        PFDO=ProfileForm(request.POST,request.FILES)
        if UFDO.is_valid() and PFDO.is_valid():
            pw=UFDO.cleaned_data.get('password')
            MUFDO =UFDO.save(commit=False)
            MUFDO.set_password(pw)
            MUFDO.save()

            MPFDO=PFDO.save(commit=False)
            MPFDO.username = MUFDO
            MPFDO.save()
            MUFDO.save()

            MPFDO=PFDO.save(commit=False)
            MPFDO.username = MUFDO
            MPFDO.save()

            message=f"Hello{MUFDO.first_name} \n Thankyou for Register with {MPFDO.Phone} \n thank You \n \t Team Ajit"
            email=UFDO.cleaned_data.get('email')
            # send_mail(
            #     'Successfully Register',
            #     message,
            #     'ajitkumarbehera432@gmail.com',
            #     [email],
            #     fail_silently=False
            # )
            
            return HttpResponseRedirect(reverse('user_login'))
        else:
            return HttpResponse('Invalid Data............')
    return render(request,'user_register.html',d) 




def user_login(request):
    if request.method=="POST":
        Un=request.POST.get('username')
        Pw=request.POST.get('Password')

        AUO=authenticate(username=Un,password=Pw)
        if AUO  and AUO.is_active:
            login(request,AUO) 
            request.session['username'] = Un
            return HttpResponseRedirect(reverse('home'))
        else:
            return HttpResponse('Invalid Cresdentials')
    return render(request,'user_login.html')


@login_required
def user_logout(request):
    logout(request)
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
