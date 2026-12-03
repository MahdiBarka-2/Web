from django.shortcuts import render
from .models import *
from django.views.generic import ListView
from django.views.generic.edit import CreateView
from django.urls import reverse_lazy

from django.http import HttpResponse, Http404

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