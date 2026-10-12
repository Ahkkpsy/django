from django.shortcuts import render
from .forms import LoginForm
from .models import customer 

def greeting(request):
    if request.method =='POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            cust = customer()
            cust.email = form.cleaned_data['email']
            cust.password = form.cleaned_data['password']
            cust.save()
            return render(request,'form-data.html',{
                'formdata': request.POST,
                'message': 'data saved to db'
            })
    
    else:
        form = LoginForm()
    
    return render(request,'index.html',{'form':form}) 
           