from django.contrib import admin
from .models import Patient, Visit

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'gender')
    search_fields = ('name',)
    list_filter = ('gender',)


@admin.register(Visit)
class VisitAdmin(admin.ModelAdmin):
    list_display = ('patient', 'visit_date', 'doctor')
    search_fields = ('patient__name', 'doctor__username')
    list_filter = ('visit_date',)
