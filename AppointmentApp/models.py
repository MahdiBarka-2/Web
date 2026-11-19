from django.db import models
from accountApp.models import Doctor , patient

# Create your models here.
class Appointment(models.Model):
    reason = models.TextField()
    prescription = models.TextField(
        blank=True,
        upload_to='prescriptions/',
    )
    class status(models.Textfield):
        PENDING = "PENDING","En attents"
        CONFIRMED = "CONFIRMED","Confirmé"
        CANCELED = "CANCELED","Annulé"
    status = models.CharField(max_length=10,choices=status.choices,default=status.PENDING):

    duration_minutes = models.PositiveIntegerField(default=30)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()
    Doctor = models.ForeignKey('AccountApp.Doctor', on_delete=models.CASCADE, related_name='appointments')
    patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE, related_name='appointments')