from django import forms
from .models import producto,cliente,proveedor,Vendedor


class ProductoForm(forms.ModelForm):
    class Meta:
        model = producto
        fields = ['nombre', 'descripcion', 'precio', 'stock', 'proveedor']

class ClienteForm(forms.ModelForm):
    class Meta:
        model = cliente
        fields = ['nombre', 'direccion', 'telefono', 'email']

class proveedorForm(forms.ModelForm):
    class Meta:
        model = proveedor
        fields = ['nombre', 'direccion', 'telefono', 'email']

class vendedorForm(forms.ModelForm):
    class Meta:
        model = Vendedor
        fields= ['nombre', 'email']
