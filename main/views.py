
from django.shortcuts import render,redirect
from django.http import HttpRequest,HttpResponse
import requests
from .models import My_info


def home(request:HttpRequest):
    
    info=My_info.objects.first()
    
    
    
    context={
        'info':info
    }

    return render(request,'index.html',context=context)



