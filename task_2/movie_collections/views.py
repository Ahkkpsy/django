from django.shortcuts import render
from .forms import LoginModelForms
 
def movie_collections(request):
    if request.method =='POST':
        form = LoginModelForms(request.POST)
        if form.is_valid():
            cine = form.save()
            return render(request,'form-data.html',{
                            
                            'message': 'data saved to db',
                            'cine' : cine
                            
                        })
    else:
        form = LoginModelForms()
    
    return render(request,'index.html',{'form':form})        
