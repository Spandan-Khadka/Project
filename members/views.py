from django.shortcuts import render, get_object_or_404
from .models import Table1

def view1(request):
    memberobj = Table1.objects.all().values()
    return render(request,"all.html",{'memberz' : memberobj})

def details(request,id):
    memberobj = get_object_or_404(Table1, id=id)   
    return render(request,"details.html",{'member' : memberobj,})

def index(request):
    return render(request,"index.html",{})
