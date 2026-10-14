from django import forms
from .models import cinephiles_1

class LoginModelForms(forms.ModelForm):
    class Meta:
        model = cinephiles_1
        fields = '__all__'

