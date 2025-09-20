from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import authenticate
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import PatientForm, VisitForm
from .models import Patient, Visit
from django.contrib import messages

def welcome_page(request):
    return render(request, 'welcome.html')

from django.contrib.auth import login, logout, authenticate
from django.shortcuts import render, redirect
from django.contrib import messages

def login_view(request):
    
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        
        user = authenticate(request, username=username, password=password)
        
        
        if user is not None:
            login(request, user)
            
            
            
            # Redirect based on user group
            if user.groups.filter(name="Manager").exists():
    
                return redirect('manager_dashboard')
            elif user.groups.filter(name="Doctor").exists():
                
                return redirect('doctor_dashboard')
            else:
                
                return redirect('welcome')
        else:
        
            messages.error(request, 'Invalid username or password')
    else:
        
    
     return render(request, 'login.html')

def check_group(user, group_name):
    return user.groups.filter(name=group_name).exists()

@login_required
def patient_entry(request):
    if not request.user.groups.filter(name="Manager").exists():
        return redirect('patient_list')

    if request.method == 'POST':
        form = PatientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('patient_list')
    else:
        form = PatientForm()
    return render(request, 'patient_entry.html', {'form': form})

@login_required
def patient_list(request):
    patients = Patient.objects.all()
    return render(request, 'patient_list.html', {'patients': patients})

@login_required
def add_visit(request, patient_id):
    patient = get_object_or_404(Patient, id=patient_id)
    if request.method == 'POST':
        form = VisitForm(request.POST)
        if form.is_valid():
            visit = form.save(commit=False)
            visit.patient = patient
            visit.doctor = request.user
            visit.save()
            return redirect('patient_history', patient_id=patient.id)
    else:
        form = VisitForm()
    return render(request, 'add_visit.html', {'form': form, 'patient': patient})

@login_required
def patient_history(request, patient_id):
    if not (check_group(request.user, "Doctor") or check_group(request.user, "Manager")):
        return render(request, "permission_denied.html")

    patient = get_object_or_404(Patient, id=patient_id)
    visits = patient.visits.all().order_by('-visit_date')

    context = {
        "patient": patient,
        "visits": visits,
        "is_doctor": check_group(request.user, "Doctor"),
    }
    return render(request, 'patient_history.html', context)  # FIXED: removed extra quote

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def manager_dashboard(request):
    if not check_group(request.user, "Manager"):
        return render(request, "permission_denied.html")
    return render(request, "manager_dashboard.html")

@login_required
def doctor_dashboard(request):
    if not check_group(request.user, "Doctor"):
        return render(request, "permission_denied.html")
    return render(request, "doctor_dashboard.html")
