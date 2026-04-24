from django.db import models

# Create your models here.
class Students(models.Model):
     
     roll = models.IntegerField()
     name = models.CharField(max_length=100)
     div = models.CharField(max_length=50)
    