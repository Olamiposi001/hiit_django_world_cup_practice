from django.shortcuts import render, redirect
from django.http import HttpResponse

# Create your views here.
def home(request):
    return render(request, 'index.html')


def about(request):
    return HttpResponse("<b>My About Page!!!!!</b>")


def gotogoogle(request):
    return redirect("https://www.google.com")


def my_users(request):
    return HttpResponse("<b>My Users are here</b>")