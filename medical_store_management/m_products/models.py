from django.db import models
class product(models.Model):
    medicine_name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.IntegerField()
    stock = models.IntegerField(default=0)