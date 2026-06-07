from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('register/company/', views.CompanyRegisterView.as_view(), name='register_company'),
]