from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Doctor

class UserRegisterForm(UserCreationForm):
    is_doctor = forms.BooleanField(required=False)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'is_doctor', 'is_patient']

class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ['full_name', 'specialization', 'location', 'hospital_name', 'image']
