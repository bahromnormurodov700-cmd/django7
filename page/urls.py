from django.urls import path

from page import views

urlpatterns = [
    path('',views.get_car, name='car-list'),  #car delete
    path('get/',views.get_car,name='get'),
    path('create/',views.create_car,name='create'),
    path('update/<int:pk>/',views.get_update,name='update'),
    path('delete/<int:pk>/',views.delete_new,name='delete'),

]

