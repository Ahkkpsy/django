from django import forms
from .models import user

class SignupForm(forms.ModelForm):
    class Meta:
        model = user
        fields = ['username', 'email', 'password']
        widgets = {
            'password': forms.PasswordInput()
        }