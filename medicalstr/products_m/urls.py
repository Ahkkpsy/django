from . import views
from django.urls import path

urlpatterns = [
        path('',views.product_create,name='insertproduct'),
        path('retrieve/',views.product_read,name='retrieveproduct'),
        path('update/<int:id>/',views.product_update,name='updateproduct'),
        path('delete/<int:pk>/',views.product_delete,name='deleteproduct'),
        
    ]
