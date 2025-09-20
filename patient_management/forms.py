from django import forms
from .models import Patient, Visit

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['name', 'age', 'gender']

class VisitForm(forms.ModelForm):
    class Meta:
        model = Visit
        fields = ['diagnosis', 'medicine', 'notes']
