from django import forms
from .models import Hostel
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser
from django import forms
from .models import Booking

class HostelForm(forms.ModelForm):
    class Meta:
        model = Hostel
        fields = ['name', 'location', 'price', 'amenities', 'image', 'house_type']
        widgets = {
            'house_type': forms.Select(attrs={'class': 'form-select'}),
        }



class SignUpForm(UserCreationForm):
    first_name = forms.CharField(max_length=50, required=True)
    last_name = forms.CharField(max_length=50, required=True)
    email = forms.EmailField(required=True)
    user_type = forms.ChoiceField(choices=CustomUser.USER_TYPE_CHOICES)

    class Meta:
        model = CustomUser
        fields = ['first_name', 'last_name', 'email', 'username', 'password1', 'password2', 'user_type']




class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = ['phone_number', 'booking_fee']
        widgets = {
            'booking_fee': forms.NumberInput(attrs={'readonly': 'readonly', 'class': 'form-control'}),
            'phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter phone number (254...)'}),
        }
