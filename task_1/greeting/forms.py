from django import forms

class LoginForm(forms.Form):
    username = forms.CharField()
    email = forms.EmailField()
    age = forms.IntegerField()
    address = forms.CharField()
    