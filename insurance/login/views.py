from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login,logout,authenticate
from .form import create_user_form
def login_page(request):
        form=create_user_form()

        if request.method=='POST':
                form=create_user_form(request.POST)
                if form.is_valid():
                    form.save()
        context={'form':form}
        return render(request,'login.html',context)
        

