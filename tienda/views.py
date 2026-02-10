from django.shortcuts import render

# Create your views here.
from .models import *

def lista_productos(request):
    productos = producto.objects.all()
    return render(request, 'lista_productos.html', {'productos': productos})
