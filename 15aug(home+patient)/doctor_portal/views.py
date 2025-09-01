from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from patient_portal.models import Appointment
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm

def index(request):
    return HttpResponse("Welcome to Doctor Portal")




def doctor_login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('doctor_dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'doctor_portal/loginofdoc.html', {'form': form})

@login_required
def doctor_dashboard(request):
    doctor = request.user.doctor  # get the linked Doctor instance
    appointments = Appointment.objects.filter(doctor=doctor)
    return render(request, 'doctor_portal/dashboard.html', {'appointments': appointments})