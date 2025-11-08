"""
URL configuration for employeerecordmanagement project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from employeerecordmanagement import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # EMPLOYEE INDEX PAGE
    path('index/', views.index, name='index'),

    # EMPLOYEE SIGNUP PAGE
    path('signup/', views.sign_up, name='signup'),
    path('signup_submit/', views.sign_up_submit, name='sign_up_submit'),
    
    # EMPLOYEE LOGIN PAGE
    path('login/', views.login, name='login'),
    path('home/',views.home, name='home'),

     # EMPLOYEE PROFILE PAGE
    path('profile/', views.emp_profile, name='emp_profile'),
    path('profile/<str:email>', views.emp_profile, name='emp_profile'),
    path('showall/', views.showall, name=''),

    # ADMIN LOGIN PAGE
    path('admin login/', views.admin_login, name='admin_login'),
]