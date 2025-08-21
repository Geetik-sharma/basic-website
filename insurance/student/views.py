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
def signup(request):
    if request.method=='POST':
        #geting all the parameter of the singup
        print("yes")
        username=request.POST['username']
        phone=request.POST['phone']
        email=request.POST['email']
        pass1=request.POST['pass1']
        pass2=request.POST['pass2']
        print(username,phone,email,pass1,pass2)
        #check

        #creating user
        user=User.objects.create_user(username,email,pass1)
        user.save()
        return redirect("home")
        

    else:
        return HttpResponse("404 Not-Found")