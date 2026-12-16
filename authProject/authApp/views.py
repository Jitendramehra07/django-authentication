from django.shortcuts import render

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login,logout

# Create your views here.

def home(request):
    return render(request,'templates/auth/register.html')

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request,user)
            return 'success'
    else:
        form = UserCreationForm()
    return render(request,'auth/register.html',{'form':form} ) 



def login_View(request):
    pass

def dashboard_view(request):
    pass

def logout_View(request):
    pass