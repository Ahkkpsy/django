from django.shortcuts import render
from .form import LoginForm
from .models import cinephile

def movieyear(request):
    if request.method == 'POST':
        
        form = LoginForm(request.POST)
        if form.is_valid():
            cine = cinephile()
            cine.movies = form.cleaned_data['movies']
            cine.year = form.cleaned_data['year']
            cine.save()
            return render(request,'form-data.html',{
                'formdata': request.POST,
                'message': 'data saved to db'
            })
    
    else:
        form = LoginForm()
    
    return render(request,'index.html',{'form':form})
