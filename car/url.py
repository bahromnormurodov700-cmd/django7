from django.urls import path
from car import views

urlpatterns = [
    path('list/', views.get_car, name='car-list'),
    path('create/', views.create_car, name='car-create'),

    path('detail/<int:pk>/', views.car_detail, name='car-detail'),
]