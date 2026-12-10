from django import forms
from AppointmentApp.models import Appointment


class appointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['appointment_date', 'reason']
        labels = {
            'appointment_date': 'Date du rendez-vous',
            'Reason': 'Motif du rendez-vous'
        }
        widgets = {'appointment_date': forms.DateTimeInput(attrs={'type': 'datetime-local'},format='%Y-%m-%dT%H:%M'),
        'Reason': forms.Textarea(attrs={'rows': 4, 'cols': 40})
        }