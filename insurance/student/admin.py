

# Register your models here.
from django.contrib import  admin
from .models import product,users
admin.site.register(product)
admin.site.register(users)