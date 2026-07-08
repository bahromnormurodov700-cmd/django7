from django.conf import settings
from django.contrib.auth import authenticate, login, logout
from django.core.mail import send_mail
from django.shortcuts import render, redirect, get_object_or_404
from account.forms import RegistrationForm,forms
from account.models import Profile


# Create your views here.

def register_view(request):
    if request.method=='POST':
        form=RegistrationForm(request.POST)
        if form.is_valid():
            user=form.save()
            send_mail(
                subject="Temur Ustoz,Ustudy",
                message="UZINFOCOM ",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=["aliyer.temur95@gmail.com","isfan13082010@gmail.com",user.email],
                fail_silently=False

            )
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


def get_car(request, pk):
    car = get_object_or_404(car, pk=pk)
    return render(request, 'page/detail.html', {
        'car': car
    })


from django.core.mail import EmailMultiAlternatives


def send_html_email():
    subject = "HTML email sinovi"

    from_email = "your-email@gmail.com"

    to = ["receiver@gmail.com"]

    text_content = "Bu oddiy email matni."

    html_content = "<h1>Salom</h1><p>Bu <strong>HTML</strong>




```
f













def send_email_code(request):

    if request.method=='POST':
        print('nima')
        form=RessetPasswordForm(request.POST)
        if form.is_valid():
            user=C







def send_login_email(user,code):

    account_url=
