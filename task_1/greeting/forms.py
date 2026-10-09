from django import forms

class loginform(forms.form):
    username = forms.CharField()
    email = forms.EmailField()
    age = forms.IntegerField()
    address = forms.CharField()