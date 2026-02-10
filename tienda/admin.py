from django.contrib import admin

# Register your models here.
from tienda.models import *

admin.site.register(proveedor)
admin.site.register(cliente)
admin.site.register(Vendedor)
admin.site.register(producto)
admin.site.register(pedido)
admin.site.register(detalle_pedido)