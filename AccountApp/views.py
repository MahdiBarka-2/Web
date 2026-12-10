from django.shortcuts import render
from .models import *
from django.views.generic import ListView
from django.views.generic.edit import CreateView
from django.views.generic import UpdateView
from django.views.generic import DeleteView
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from django.http import HttpResponse, Http404
from AppointmentApp.models import Appointment
from AppointmentApp.forms import appointmentForm

def home(request):
    return HttpResponse("Hello 3A27! Welcome to the home page.")

def list_specialities(request):
    specialities = Speciality.objects.all()
    return render(request, 'account/liste.html', {'specialities': specialities})

def detail_speciality(req,id):
    try:
        speciality = Speciality.objects.get(id=id)
        liste_doc = speciality.doctors.all()
    except Speciality.DoesNotExist:
        raise Http404("Speciality does not exist")
    return render(req, 'account/detailSpeciality.html', {'spec': speciality, 'doctors': liste_doc})

class ListeSpecialitiesView(ListView):
    model = Speciality
    template_name = 'account/liste.html'
    context_object_name = 'specialities'

class AddSpecialityView(CreateView):
    model = Speciality
    template_name = 'account/form.html'
    fields = '__all__'
    success_url = reverse_lazy('listSpecialities')

class ListePatientsView(ListView):
    model = Patient
    template_name = 'account/liste_Patients.html'
    context_object_name = 'patients'

class MesRendezvous(ListView):
    model = Appointment
    context_object_name = 'ListeRendezvous'
    template_name = 'account/RendezvousByPatient.html'
    def get_queryset(self):
        self.patient=get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return Appointment.objects.filter(patient=self.patient).select_related('doctor')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context

class updateRendezvousView(UpdateView):
    model = Appointment
    template_name = 'account/rdv_patient_form.html'
    #fields =['appointment_date', 'reason']
    form_class = appointmentForm
    success_url = reverse_lazy('MesRendezvous')
    def get_success_url(self):
        return reverse_lazy('MesRendezvous', args=[self.object.patient.id]) 

class deleteRendezvousView(DeleteView):
    model = Appointment
    template_name = 'account/confirm_rdv_delete.html'
    success_url = reverse_lazy('MesRendezvous')
    def get_success_url(self):
        return reverse_lazy('MesRendezvous', args=[self.object.patient.id])