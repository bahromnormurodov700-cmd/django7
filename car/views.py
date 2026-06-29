from django.shortcuts import render, redirect
from car.Forms import CarForm
from .models import Car
# from .forms import CarForm

def get_car(request):
    cars = Car.objects.all().order_by('id')
    context = {'cars': cars}
    return render(request, 'page/list.html', context)


def create_car(request):
    if request.method == 'POST':
        form = CarForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('car-list')
    else:
        form = CarForm()
    return render(request, 'page/create.html', {'form': form})