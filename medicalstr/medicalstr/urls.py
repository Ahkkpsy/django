from django.contrib import admin
from django.urls import path,include
from store_m import views
from django.views.generic.base import RedirectView
from django.shortcuts import redirect
urlpatterns = [
      path('', lambda request: redirect('login')),
    path('products/',include('products_m.urls')),
    path('store/',include('store_m.urls')),
    
]
