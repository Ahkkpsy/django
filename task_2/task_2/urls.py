from django.urls import path,include
from movie_collections import views
urlpatterns = [
    path('',views.movie_collections),
    path('moviessapi/', include('moviessapi.urls'))
]

