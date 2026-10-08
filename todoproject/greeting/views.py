from django.shortcuts import render
from .forms import loginform

def greeting(request):
    
    if request.method == 'POST':
        form = loginform(request.POST)
        return render(request, 'form-data.html',{
            'formdata': request.POST, 
            'email': form['email'].value
                        
        })
    return render(request, 'index.html')
