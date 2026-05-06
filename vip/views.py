from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def ele(request):
    return HttpResponse('hay')

def sel(request):
    return HttpResponse('salom')
def shel(request):
    return HttpResponse('hay bro')