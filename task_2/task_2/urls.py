from django.urls import path
from movie_collections import views
urlpatterns = [
    path('',views.movie_collections),
]
