from django.shortcuts import render
def lib(request):
    return render(request,'index.html')

def age_lib(request):
    age = 23
    return render(request,'age.html',{'age':age})
    