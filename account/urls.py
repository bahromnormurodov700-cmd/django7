from tempfile import template

from django.urls import path
from django.views.generic import TemplateView

from account import views
from config.settings import TEMPLATES

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('car/<int:pk>/', views.get_car, name='car-detail'),
    # path('send/email/', TemplateView.as_view(template_name=, name='car-detail'),

]

