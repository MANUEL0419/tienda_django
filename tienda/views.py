from django.shortcuts import render, redirect, get_object_or_404
from .models import producto, cliente, proveedor,Vendedor
from .forms import ProductoForm, ClienteForm, proveedorForm,vendedorForm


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

#Creacion de vista para clientes

def lista_clientes(request):
    clientes = cliente.objects.all()
    return render(request, 'clientes/lista.html', {'clientes': clientes})

def crear_cliente(request): 
    form = ClienteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_clientes')

    return render(request, 'clientes/form.html', {'form': form})

def editar_cliente(request, id):
    clientes = get_object_or_404(cliente, id=id)
    form = ClienteForm(request.POST or None, instance=clientes)

    if form.is_valid():
        form.save()
        return redirect('lista_clientes')

    return render(request, 'clientes/form.html', {'form': form})

def eliminar_cliente(request, id):
    clientes = get_object_or_404(cliente, id=id)
    clientes.delete()
    return redirect('lista_clientes')

#creacion de vista para proveedores

def lista_proveedores(request):
    proveedores = proveedor.objects.all()
    return render(request, 'proveedores/lista.html', {'proveedores': proveedores})

def crear_proveedor(request):
    form = proveedorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_proveedores')

    return render(request, 'proveedores/form.html', {'form': form})

def editar_proveedor(request, id):
    proveedores = get_object_or_404(proveedor, id=id)
    form = proveedorForm(request.POST or None, instance=proveedores)

    if form.is_valid():
        form.save()
        return redirect('lista_proveedores')

    return render(request, 'proveedores/form.html', {'form': form})

def eliminar_proveedor(request, id):
    proveedores = get_object_or_404(proveedor, id=id)
    proveedores.delete()
    return redirect('lista_proveedores')

# creacion de vista para vendedores

def lista_vendedores(request):
    vendedores= Vendedor.objects.all()
    return render(request, 'vendedores/lista.html', {'vendedores': vendedores})

def crear_vendedor(request):
    form = vendedorForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista_vendedores')

    return render(request, 'vendedores/form.html', {'form': form})

def editar_vendedor(request, id):
    vendedores = get_object_or_404(Vendedor, id=id)
    form = vendedorForm(request.POST or None, instance=vendedores)

    if form.is_valid():
        form.save()
        return redirect('lista_vendedores')

    return render(request, 'vendedores/form.html', {'form': form})

def eliminar_vendedor(request, id):
    vendedores = get_object_or_404(Vendedor, id=id)
    vendedores.delete()
    return redirect('lista_vendedores')