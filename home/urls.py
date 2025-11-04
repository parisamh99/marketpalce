from django.urls import path 
from .views import *
from django.contrib.auth import views as auth_views
from .forms import LoginForm
app_name = 'home'

urlpatterns = [
    path('',homeview, name='home'),
    path('contact/',contact, name='contact'),
    path('about/',contact, name='about'),
    path('signup/',signup, name='signup'),
    path('login/',auth_views.LoginView.as_view(template_name='home/login.html/', authentication_form=LoginForm), name='login')
]