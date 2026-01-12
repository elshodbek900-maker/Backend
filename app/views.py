from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response

a = 36
b = 36 
c = 36
# Create your views here.
@api_view(["GET"])
def qoshish(request):
    return Response(a + b + c)

@api_view(["GET"])
def salom(request):
    return Response("Salom dunyo")