from django.contrib import admin

from .models import Doctor, Patient, Speciality, User
from AppointmentApp.models import Appointment



admin.site.register(User)
class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1
class DoctorPersClass(admin.ModelAdmin):
    inlines = [AppointmentStacked,]
admin.site.register(Doctor, DoctorPersClass)
admin.site.register(Speciality)
admin.site.register(Patient)