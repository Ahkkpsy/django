from django.urls import path
from .import views
urlpatterns = [
    path('',views.contactus,name='contact_us'),
    path('form',views.contactusform,name='contact-us-form'),
]