"""
URL configuration for siddha_clinic project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path, include
from django.shortcuts import redirect
from patient_management.views import (
    login_view, logout_view,
    manager_dashboard, doctor_dashboard,
    patient_entry, patient_list,
    add_visit, patient_history,
    welcome_page,
)

# Redirect root "/" to login page
def home_redirect(request):
    return redirect('login')

urlpatterns = [
    path('admin/', admin.site.urls),
     path('', include('patient_management.urls')),
    path('', home_redirect, name='home'),   # or use welcome_page if preferred
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    path('manager/dashboard/', manager_dashboard, name='manager_dashboard'),
    path('doctor/dashboard/', doctor_dashboard, name='doctor_dashboard'),

    path('patient_entry/', patient_entry, name='patient_entry'),
    path('patient_list/', patient_list, name='patient_list'),
    path('patient/<int:patient_id>/add_visit/', add_visit, name='add_visit'),
    path('patient/<int:patient_id>/history/', patient_history, name='patient_history'),
]


