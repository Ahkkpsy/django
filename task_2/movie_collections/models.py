from django.db import models

# Create your models here.
class cinephiles_1(models.Model):
    movies = models.CharField(max_length=100)
    year = models.IntegerField()
    genre = models.CharField(max_length=100)
    writer = models.CharField(max_length=100)
    