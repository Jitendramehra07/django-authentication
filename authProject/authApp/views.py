from django.shortcuts import render,redirect

from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login,logout
from .middlewares import auth,guest
# Create your views here.

def home(request):
    return render(request,'templates/auth/register.html')

@guest
def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect('dashboard')
    else:
        #to deal with django automatic NONE
        initial_data = {'username':'','password1':'','password2':''}
        form = UserCreationForm(initial=initial_data)
    return render(request,'auth/register.html',{'form':form} ) 


@guest
def login_View(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data = request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect('dashboard')
    else:
        initial_data = {'username':'','password':''}
        form = AuthenticationForm(initial=initial_data)
    return render(request,'auth/login.html',{'form':form})

@auth
def dashboard_view(request):
    return render(request,'dashboard.html')

def logout_View(request):
    logout(request)
    return redirect('login')