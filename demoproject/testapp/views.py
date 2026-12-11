from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def show(request):
    return HttpResponse("welcome to django")

def display(request):
    return HttpResponse("<center><h1>Fortune Cloud</h1></center>")

def index(request):
    return HttpResponse("<center><font color='red'>good morning</font></center>")