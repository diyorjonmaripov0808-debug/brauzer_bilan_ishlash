from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def birinchi(reqiest):
    return HttpResponse("brirnchi funksiya")

def ikkinchi(reqiest):
    return HttpResponse("ikkinchi funksiya")

def uchunchi(reqiest):
    return HttpResponse("uchunchi funksiya")