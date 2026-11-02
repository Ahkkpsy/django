from django.db import models
from django.conf import settings

# Create your models here.
class product(models.Model):
    medicine_name = models.CharField(max_length=500)
    stock = models.IntegerField()
    added_time = models.DateTimeField(auto_now_add=True)
    username = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,null=True,blank=True)