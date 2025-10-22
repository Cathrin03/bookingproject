
from .models import Booking, Flight
from django.forms import DateTimeInput

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={}),
            'password1': forms.PasswordInput(attrs={}),
            'password2': forms.PasswordInput(attrs={}),
        }
        help_texts = {
            'username': None,
            'password1': None,
            'password2': None,
        }

    # override password validation
    def clean_password2(self):
        password1 = self.cleaned_data.get("password1")
        password2 = self.cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            raise forms.ValidationError("Passwords don't match")
        return password2


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['seat_count']  # ✅ only seat count, user and flight filled in view
        widgets = {
            'seat_count': forms.NumberInput(attrs={
                'min': 1,
                'class': 'form-control',
                'placeholder': 'Enter seat count'
            })
        }



class FlightForm(forms.ModelForm):
    class Meta:
        model = Flight
        fields = '__all__'
        widgets = {
            'departure_time': DateTimeInput(attrs={'type': 'datetime-local'}),
            'arrival_time': DateTimeInput(attrs={'type': 'datetime-local'}),
        }
