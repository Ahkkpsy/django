from django.contrib import admin
from django.urls import path,include
from store_m import views
from django.views.generic.base import RedirectView
from django.shortcuts import redirect
urlpatterns = [
      path('', lambda request: redirect('login')),
    path('products/',include('products_m.urls')),
    path('signup/',views.signup_page,name='signup'),
    path('login/',views.login_page,name='login'),
    path('logout/', views.logout_view,name='logout'),

]
