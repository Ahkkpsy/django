from django.shortcuts import render, redirect
from .forms import ProductForm
from .models import product
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required

#insert medicines

@login_required(login_url='/login/')
def product_create(request):
    
    if product.objects.count() >= 5:
            return redirect('insertproduct')
    
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('retrieveproduct')
    else:
        form =ProductForm()
    return render(request, 'medicine_list.html', {'form': form})


# to read
@login_required(login_url='/login/')

def product_read(request):
    product_list = product.objects.all().order_by('id')

    paginator = Paginator(product_list, 1)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'retrieve.html', {'page_obj': page_obj})

#to update 
def product_update(request, id):
    uproduct = product.objects.get(pk=id)
    if request.method == 'POST':
        form = ProductForm(request.POST,instance=product)
        if form.is_valid():
            form.save()
            return redirect('retrieveproduct')
    else:
        form =ProductForm(instance=uproduct)           
    return render(request, 'update.html', {'form': form})


#to delete 
def product_delete(request,pk):
    dproduct=product.objects.get(pk=pk)  
    if request.method == 'POST':
        dproduct.delete()
        return redirect('retrieveproduct')
    
    return render(request,'delete.html',{'dproduct':product})


