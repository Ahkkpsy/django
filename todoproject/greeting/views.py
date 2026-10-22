from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required,user_passes_test
from django.contrib.auth import logout
from django.shortcuts import render,redirect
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


def pages(request, title):
    return render(request,'pages.html',{'title':title})
def count(request, num):
    return render(request,'count.html',{'num':num})  

    
#signup    
def signup_page(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('createproduct')
    else:
        form = UserCreationForm()    
    return render(request,'signup.html',{'form':form})    


#login
def login_page(request):
    if request.method =='POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request,user)
            return redirect('home')
    else:
        form = AuthenticationForm()    
    return render(request,'login.html',{'form':form})    

#logout 
@login_required(login_url='/login/')
def logout_view(request):
    if request.method =='POST':
        logout(request)
        return redirect('login')
    
    context = {
        
        'user': request.user
    }
    
    return render(request,'logout.html',context)

#Check is user logged in before showing page

@login_required(login_url='/login')
def aboutus(request):
    return render(request,'about-us.html')


#Limiting access to logged-in users that pass a test

def user_check(user):
    return user.username.endswith('@example.com')

@login_required(login_url='/login/')
@user_passes_test(user_check,login_url='/login/')
def aboutus(request):
    return render(request,'about-us.html')