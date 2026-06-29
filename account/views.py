from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from account.forms import RegistrationForm,forms
from account.models import Profile


# Create your views here.

def register_view(request):
    if request.method=='POST':
        form=RegistrationForm(request.POST)
        if form.is_valid():
            user=form.save()
            Profile.objects.create(user = user)
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
                return redirect('get')
            else:
                return redirect('register')
    else:
        form=RegistrationForm()
    return render(request,'account/register.html',{'form':form})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("car-list")

    return render(request, "account/login.html")
def logout_view(request):
    logout(request)
    return redirect('login')
