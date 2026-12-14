from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Reading, Meter

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=15, required=False)
    class Meta:
        model = User
        fields = ("username","email","phone","password1","password2")

class ReadingForm(forms.ModelForm):
    class Meta:
        model = Reading
        fields = ("meter","reading_date","units","previous_units")
        widgets = {"reading_date": forms.DateInput(attrs={"type":"date"})}

class MeterForm(forms.ModelForm):
    class Meta:
        model = Meter
        fields = ("owner","meter_number","location","tariff_per_unit","is_active")
