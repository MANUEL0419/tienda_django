
from django.urls import path
from .views import *


urlpatterns = [
    path('', lista_productos, name='lista_productos'),
    path('crear/', crear_producto, name='crear_producto'),
    path('editar/<int:id>/', editar_producto, name='editar_producto'),
    path('eliminar/<int:id>/', eliminar_producto, name='eliminar_producto'),
]
