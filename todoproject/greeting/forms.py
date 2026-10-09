from django import forms
from django.core.validators import validate_email
from django.core.validators import ValidationError


def validate_not_email(value):
    if value.find('@gmail') != -1:
        raise ValidationError(
            "email is not allowed",
            params={'value':value},
        )
         
class LoginForm(forms.Form):
    email = forms.EmailField(max_length=100, min_length=10, validators=[validate_email])
    password = forms.CharField(max_length=100, min_length=6)
    
    