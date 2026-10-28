from django.urls import path,include
from greeting import views
from django.views.generic.base import RedirectView
urlpatterns = [
  path('', views.greeting,name='home'),
  path('about-us',views.aboutus,name='about-us'),
  path('pages/<str:title>/', views.pages,name='pages'),
  path('count/<int:num>/', views.count,name='count'),
  path('contact_us/', include('contactus.urls')),
  path('products/',include('products.urls')),
  path('signup/',views.signup_page,name='signup'),
  path('login/',views.login_page,name='login'),
  path('logout/', views.logout_view,name='logout'),
  path('productsapi/', include('productsapi.urls')),
  path ('fileupload/', include('filemaker.urls') ),  
]


