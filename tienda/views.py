from django.shortcuts import render, redirect, get_object_or_404
from .models import producto
from .forms import ProductoForm


def lista_productos(request):
    productos = producto.objects.all()
    return render(request, 'productos/lista.html', {'productos': productos})


def crear_producto(request):
    form = ProductoForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_productos')

    return render(request, 'productos/form.html', {'form': form})


def editar_producto(request, id):
    productos = get_object_or_404(producto, id=id)
    form = ProductoForm(request.POST or None, instance=productos)

    if form.is_valid():
        form.save()
        return redirect('lista_productos')

    return render(request, 'productos/form.html', {'form': form})


def eliminar_producto(request, id):
    productos = get_object_or_404(producto, id=id)
    productos.delete()
    return redirect('lista_productos')
