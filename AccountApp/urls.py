from django.urls import path
from .views import *

urlpatterns = [
    path('home/', home, name='homePage'),
    path('specialities/', ListeSpecialitiesView.as_view(), name='listSpecialities'),
    path('specialities/<int:id>/', detail_speciality, name='detailSpeciality'),
    path('specialities/create/', AddSpecialityView.as_view(), name='CreateSpeciality'),
]