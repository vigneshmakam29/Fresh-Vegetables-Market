from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class UserRegisterForm(UserCreationForm):
    role = forms.ChoiceField(choices=[('farmer', 'Farmer'), ('buyer', 'Buyer')], required=True)
    location = forms.CharField(max_length=255, required=True)
    
    class Meta:
        model = User
        fields = ['username', 'email', 'role', 'location']

class UserLoginForm(forms.Form):
    username = forms.CharField()
    password = forms.CharField(widget=forms.PasswordInput)
