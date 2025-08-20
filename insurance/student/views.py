from django.shortcuts import render
from django.http import HttpResponse
from .models import product
from math import ceil

# Create your views here.
def home(request):
    products=product.objects.all()
    print (products)
    n=len(products)
    nslide=n//4+ceil((n/4)-n//4)
    params={'products':products,'nslide':nslide,'range':range(1,nslide),'cards':range(3)}
    return render(request,'home.html',params)
def products(request):
    products=product.objects.all()
    print (products)
    n=len(products)
    nslide=n//4+ceil((n/4)-n//4)
    params={'products':products,'nslide':nslide,'range':range(1,nslide),'cards':range(3)}
    return render(request,'product.html',params)
def laptop(request):
    return render(request,'laptop.html')
def prodview(request,prodid):
    prod=product.objects.filter(id=prodid)
    print(prod)
    return render(request,'prodview.html',{'product':prod})
def insuguide(request):
    return render(request,'insuranceguide.html')
def understand(request):
    return render(request,'understanding.html')
def login(request):
    return render(request,'login.html')
def faq(request):
    return render(request,'FAQ.html')
def contact(request):
    return render(request,'contact.html')
def tools(request):
    return render(request,'tools.html')
def profile(request):
    return render(request,'profile.html')