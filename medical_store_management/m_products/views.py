from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from .models import product
from .forms import ProductForm


# Display medicines, search and pagination
@login_required(login_url='/login/')
def medicine_list(request):
    medicines = product.objects.all()

    search = request.GET.get('search')
    if search:
        medicines = medicines.filter(medicine_name__icontains=search)

    paginator = Paginator(medicines, 5)
    medicines = paginator.get_page(request.GET.get('page'))

    return render(request, 'medicine_list.html', {
        'medicines': medicines
    })


# Add medicine (maximum 5 medicines)
@login_required(login_url='/login/')
def product_create(request):
    if product.objects.count() >= 5:
        return redirect('medicine_list')

    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('medicine_list')
    else:
        form = ProductForm()

    return render(request, 'medicine_form.html', {'form': form})


# Update medicine
@login_required(login_url='/login/')
def product_update(request, id):
    medicine = product.objects.get(id=id)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=medicine)
        if form.is_valid():
            form.save()
            return redirect('medicine_list')
    else:
        form = ProductForm(instance=medicine)

    return render(request, 'medicine_form.html', {'form': form})


# Delete medicine
@login_required(login_url='/login/')
def product_delete(request, id):
    medicine = product.objects.get(id=id)

    if request.method == 'POST':
        medicine.delete()
        return redirect('medicine_list')

    return render(request, 'confirm_delete.html', {
        'medicine': medicine
    })