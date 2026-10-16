from django.urls import path,include
from greeting import views
from django.views.generic.base import RedirectView
urlpatterns = [
  path('', views.greeting,name='home'),
  path('about-us',views.aboutus,name='about-us'),
  path('pages/<str:title>/', views.pages,name='pages'),
  path('count/<int:num>/', views.count,name='count'),
  path('contact_us/', include('contactus.urls')),
  path('login/', RedirectView.as_view(url='/home/')),
  path('products/',include('products.urls'))
]

