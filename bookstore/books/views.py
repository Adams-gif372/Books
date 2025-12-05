from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from .forms import LibraryForm
from .models import Library
from django.contrib.auth.decorators import login_required,user_passes_test
from django.contrib.auth import login,logout

def is_admin(user):
    return user.is_authenticated and user.is_staff
# Create your views here.
#read=read records from db
def index(request):
    library=Library.objects.all
    return render (request,"index.html",{'library':library})
#CRUD
#create a record
@login_required
@user_passes_test(is_admin)
def create_library(request):
    if request.method == "POST":
        form= LibraryForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form=LibraryForm()
    return render(request,"libraryform.html",{'form':form})
#update a record
@login_required
@user_passes_test(is_admin)
def update_library(request,id):
    library=Library.objects.get(id=id)
    form=LibraryForm(instance=library)
    if request.method=="POST":
        form=LibraryForm(request.POST,instance=library)
        if form.is_valid():
            form.save()
            return redirect('index')
    return render(request,"libraryform.html",{'form':form})
#delete a record
@login_required
@user_passes_test(is_admin)
def delete_library(request,id):
    library=Library.objects.get(id=id)
    library.delete()
    return redirect('index')
#register user
def register_user(request):
    if request.method=="POST":
        form=UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form=UserCreationForm()
    return render (request,"register.html",{'form':form})
def login_user(request):
    if request.method == 'POST':
        form=AuthenticationForm(data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request, user)
            if not user.is_staff:
                 return redirect('user_dashboard')
            return redirect('index')
    else:
        form=AuthenticationForm()
    return render (request,"login.html",{'form':form})
def logout_user(request):
    logout(request)
    return redirect('login')
def home(request):
    return render(request,'home.html')
def user_dashboard(request):
    return render(request,'userdashboard.html')