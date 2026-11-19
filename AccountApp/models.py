from django.db import models
from django.contrib.auth.models import AbstactUser
from django.core.validators import MinLengthValidator , MaxLengthValidator
from dajngo.untils import timezone
from django.core.exceptions import ValidationError
# Create your models here.
class User(AbstractUser):
    pass

class Doctor(User):
    license_number = models.CharField(max_length=6,unique=True,validators=[MinLengthValidator(6),MaxLengthValidator(6)])
    Phone = models.CharField(max_length=8)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    specialities = models.ManyToManyField('Speciality', related_name='doctors')

number_validator = regex(r'^\d{8,10}$', message="Phone number must be exactly 8 digits.")

def validate_birth_date(v):
    if v > timezone.localdate():
        raise ValidationError("Birth date cannot be in the future.")

class Patient(User):
   
    national_id = models.CharField(max_length=8,unique=True,validators=[number_validator])
    Phone = models.CharField(max_length=8,validators=[number_validator])
    birth_date = models.DateField(validators=[validate_birth_date])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

class Speciality(models.Model):
    name = models.CharField(max_length=255,unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    doctors = models.ManyToManyField('Doctor', related_name='specialities', blank=True)
    