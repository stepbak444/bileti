from django import forms
from .models import Place
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
class PlaceFormn(forms.ModelForm):
    class Meta:
        model = Place
        fields = ('title', 'date', 'img', 'location', 'price',)

class RegisterFrom(UserCreationForm):
    email = forms.EmailField(label='Email')

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")