from django import forms

class LoginForm(forms.Form):
    movies = forms.CharField(max_length=100)
    year = forms.IntegerField(max_value=2026, min_value=6)
