from django.db import models

# Create your models here.
class product(models.Model):
    medicine_name = models.CharField(max_length=500)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()