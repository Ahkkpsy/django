from django.urls import path,include
from m_store import views
from django.views.generic.base import RedirectView
urlpatterns = [
    path('', views.signup, name='home'),
    path('about-us/', views.aboutus, name='about-us'),
    path('login_page/', views.user_login, name='login'),
     path('medicines/', include('m_products.urls')),

]
