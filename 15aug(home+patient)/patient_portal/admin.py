from django.contrib import admin
from .models import Specialty, Doctor, Appointment

@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'qualification', 'specialty')
    list_filter = ('specialty',)
    search_fields = ('name', 'qualification')

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'date', 'time_slot', 'status', 'created_at')
    list_filter = ('status', 'date', 'doctor')
    search_fields = ('patient__username', 'doctor__name')
