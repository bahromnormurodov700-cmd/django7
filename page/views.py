from django.contrib.auth.decorators import login_required
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.template.defaultfilters import add

from .forms import CarForm
from .models import Car


# Create your views here.

def get_hello(request):
    return HttpResponse("<h>Nmaa Gap</h>")



def create_car(request):
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            return redirect('list')
        else:
            print(form.errors)

    else:
        form = CarForm()

    return render(request, 'page/create.html', {'form': form})



def get_car(request):
    car=Car.objects.all()
    print(car)
    context= {
        'car': car
    }
    return render(request,'page/list.html',context)

def get_update(request, pk):
    car = Car.objects.get(pk=pk)
    if request.method == 'POST':
        brand = request.POST.get('brand', car.brand)
        model = request.POST.get('model', car.model)
        year = request.POST.get('year', car.year)
        image = request.FILES.get('image', car.image)
        color = request.POST.get('color', car.color)
        price = request.POST.get('price', car.price)
        mileage = request.POST.get('mileage', car.mileage)


        if all([brand, model, year,image,color, price,mileage]):
            car.brand = brand
            car.model = model
            car.year = year
            car.image=image
            car.color=color
            car.price = price
            car.mileage = mileage
            car.save()

            return redirect('list')

    # ⚠️ ЭТО ОБЯЗАТЕЛЬНО ДОЛЖНО БЫТЬ СНАРУЖИ
    return render(request, 'page/update.html', {'car': car})


def delete_new(request,pk):
    car=Car.objects.get(pk=pk)
    if request.method=='POST':
        car.delete()
        return redirect('car-list')
    else:
        return render(request,'page/delete.html',{'car':car})


@login_required
def like_new(request,pk):
    new= get_object_or_404(Car,pk=pk)

    if request.user in new.likes.all():
        new.likes.add(request.user)
    else:
        new.likes,add(request.user)

    return redirect("")


