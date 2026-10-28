from django.shortcuts import render,redirect,get_object_or_404
from django.core.paginator import Paginator
from .forms import ProductForm
from .models import products
from django.http import HttpResponse
from django.template.loader import get_template,render_to_string
from xhtml2pdf import pisa
from io import BytesIO
from django.utils.html import strip_tags
from django.core.mail import send_mail
from rest_framework.decorators import api_view,permission_classes
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny


def product_create(request):
    if request.method =='POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ProductForm()    
    return render(request,'create.html',{'form':form})    


def product_read(request):
    product_list = products.objects.all()
    return render(request,'retrieve.html',{'product_list':product_list})

def product_update(request, id):
    product = products.objects.get(pk=id)
    if request.method == 'POST':
        form = ProductForm(request.POST,instance=product)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form =ProductForm(instance=product)           
    return render(request, 'update.html', {'form': form})


from django.shortcuts import render
def product_delete(request,pk):
    product=products.objects.get(pk=pk)  
    if request.method == 'POST':
        product.delete()
        return redirect('home')
    
    return render(request,'delete.html',{'product':product})

def listing(request):
    product_list = products.objects.all()
    paginator = Paginator(product_list, 3)  # Set the number of items per page

    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'list.html', {'page_obj': page_obj}) 

#api CRUD CREATE
from products.forms import ProductForm
@api_view(['POST'])
@permission_classes((AllowAny,))
def create_product(request):
    form = ProductForm(request.POST)
    if form.is_valid:
        product = form.save()
        return Response({'id': products.id}, status=status.HTTP_201_CREATED)
    return Response(form.errors,status=status.HTTP_400_BAD_REQUEST)









#PDF 
def generate_pdf(request,pk):
    
    product = get_object_or_404(products,pk=pk)
    template = get_template('product_pdf.html')
    html =template.render({'product':product})
    
    buffer = BytesIO()
    
    pisa_status = pisa.CreatePDF(html,dest=buffer)
    
    if pisa_status.err:
        return HttpResponse('PDF creqation errror!')
    else:
        response = HttpResponse(buffer.getvalue(), content_type='application/pdf')
        response['Content-Disposition'] = 'attachment; filename="{}.pdf"'.format(product.name)
        return response
    
#EMAIL
def send_product_email(request,pk):
    product = products.objects.get(pk=pk)
    
    subject = f"new product : {product.name}"
    
    from_email = "user123@gmail.com"
    receipient_list = ['your mailtrap_inbox@mailtrap.io']
    html_message = render_to_string('product_email.html',{'product':product})
    plain_message = strip_tags(html_message)
    send_mail(subject,plain_message,from_email,receipient_list,html_message=html_message)
    return HttpResponse('email sent successfully')
