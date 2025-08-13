from django.shortcuts import render,redirect
from application.models import*
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
# Create your views here.
def home(request):
    return render(request, 'index.html')


def aboutus(request):
    return render(request, 'about.html')

def problemstatement(request):
    return render(request, 'problemstatement.html')



def registration(request): 
    if request.method=="POST":
        a=request.POST.get('name')
        b=request.POST.get('email')
        c=request.POST.get('phone')
        d=request.POST.get('message')
        info= enquiry_table(name=a,email=b,phone=c,message=d)
        info.save()

        messages.success(request,'Form data successfully submited')
    return render(request, 'registration.html')

# def login_user(request):
#     if request.method =='POST':
#         a=request.POST.get('username')
#         b=request.Post.get('password')
#     return render(request, 'login.html')

# def logout_view(request):
#     logout(request)
#     return redirect('login')


def login_user(request):
    if request.method == "POST":
        a = request.POST['username']
        b = request.POST['password']
        
        user = authenticate(request, username = a, password = b)

        if user is not None:
            # is not None is keyword None 'N' is capital which check above user (username and password) is available in database or not

            login(request, user)
            # Redirect to a success page.
            return redirect('dashboard')
            # redirect('dashboard') - dashboard is a technical name not a path name, give technical name of that function from where dashboard.html page will render
            
            # from django.shortcuts import redirect, render - this module we need to import in same file, to access redirect() where only path name should be call
        else:
            # display 'invalid login' error message
            messages.error(request, 'In-correct username or password!..')    
        
    return render(request, 'login.html')


# Remember for login authorization no need to create model
# as from super admin we can create admin user and using login authorization we can login to dashboard for admin view


def dashboard(request):
    data = enquiry_table.objects.all()
    dict1 = {'information':data}
    return render(request,'dashboard.html',dict1)