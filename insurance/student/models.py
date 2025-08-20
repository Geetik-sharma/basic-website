

# Create your models here.
from django.db import models
class product(models.Model):
    product_id=models.AutoField
    prodname=models.CharField(max_length=50,default='Product_Name')
    prodprice=models.IntegerField(default=0)
    productrester=models.DateField
    desc=models.CharField(max_length=200,default='Product Description')
    prodimg=models.ImageField(upload_to='static/prodimg',default='error')
    category=models.CharField(max_length=50,default='category')

    def __str__(self):
        return self.prodname
    
class users(models.Model):
    username=models.CharField(max_length=50)
    phone=models.IntegerField
    email=models.CharField(max_length=100)
    password=models.CharField
    