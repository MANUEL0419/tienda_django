
from django.urls import path
from .views import *


urlpatterns = [
    path('', lista_productos, name='lista_productos'),
    path('crear/', crear_producto, name='crear_producto'),
    path('editar/<int:id>/', editar_producto, name='editar_producto'),
    path('eliminar/<int:id>/', eliminar_producto, name='eliminar_producto'),

    path('clientes/', lista_clientes, name='lista_clientes'),
    path('clientes/crear/', crear_cliente, name='crear_cliente'),
    path('clientes/editar/<int:id>/', editar_cliente, name='editar_cliente'),
    path('clientes/eliminar/<int:id>/', eliminar_cliente, name='eliminar_cliente'),


    path('proveedores/', lista_proveedores, name='lista_proveedores'),
    path('proveedores/crear/', crear_proveedor, name='crear_proveedor'),
    path('proveedores/editar/<int:id>/', editar_proveedor, name='editar_proveedor'),
    path('proveedores/eliminar/<int:id>/', eliminar_proveedor, name='eliminar_proveedor'),


    path('vendedores/', lista_vendedores, name='lista_vendedores'),
    path('vendedores/crear/', crear_vendedor, name='crear_vendedor'),
    path('vendedores/editar/<int:id>/', editar_vendedor, name='editar_vendedor'),
    path('vendedores/eliminar/<int:id>/', eliminar_vendedor, name='eliminar_vendedor'),

]
