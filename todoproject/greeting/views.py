from django.shortcuts import render
from .forms import LoginModelForm
from .models import customer

def greeting(request):
    if request.method =='POST':
        form = LoginModelForm(request.POST)
        if form.is_valid():
            cust = form.save()
            
            return render(request,'form-data.html',{
                'formdata': request.POST,
                'message': 'data saved to db'
            })
    
    else:
        form = LoginModelForm()
    
    return render(request,'index_data.html',{'form':form}) 
           
           
def greeting_1(request):
    data = customer.objects.all()
    cust = customer.objects.get(pk=2)
    return render(request,'index_data.html',{'data':data,'cust':cust})

def aboutus(request):
    return render(request,'about-us.html')
def pages(request, title):
    return render(request,'pages.html',{'title':title})
def count(request, num):
    return render(request,'count.html',{'num':num})  
    