from django.contrib import admin
from django.urls import path
from .views import (
    welcome_page,
    login_view, logout_view,
    manager_dashboard, doctor_dashboard,
    patient_entry, patient_list,
    add_visit, patient_history,
)

urlpatterns = [
    path('', welcome_page, name='welcome'),  # root shows welcome page
    path('admin/', admin.site.urls),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('manager/dashboard/', manager_dashboard, name='manager_dashboard'),
    path('doctor/dashboard/', doctor_dashboard, name='doctor_dashboard'),
    path('patient_entry/', patient_entry, name='patient_entry'),
    path('patient_list/', patient_list, name='patient_list'),
    path('patient/<int:patient_id>/add_visit/', add_visit, name='add_visit'),
    path('patient/<int:patient_id>/history/', patient_history, name='patient_history'),
]
