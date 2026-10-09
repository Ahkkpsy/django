from django.shortcuts import render
from .forms import LoginForm
def greeting(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        return render(request,'form-data.html',{
            'formData': request.POST,
            'email': form['email'].value
        })
    return render(request,'index.html')