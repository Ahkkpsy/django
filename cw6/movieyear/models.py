from django.db import models

# Create your models here.
class cinephile(models.Model):
    movies = models.CharField(max_length=100)
    year = models.IntegerField()
    