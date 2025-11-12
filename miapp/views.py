from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def saludo(request):
    return render(request,"1-index.html")

def respuesta(request):
    return render(request, "2-index.html")

