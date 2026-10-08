from django import forms

class loginform(forms.Form):
    email = forms.CharField()
    password = forms.CharField()
    
    