from django.contrib import admin
from .models import Producto, Pedido, DetallePedido

admin.site.register(Producto)

class DetallePedidoInline(admin.TabularInline):
    model = DetallePedido
    extra = 0

@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ('id', 'usuario', 'fecha_creacion', 'total', 'estado')
    list_filter = ('estado', 'fecha_creacion')
    list_editable = ('estado',) # Para actualizar el seguimiento fácilmente
    inlines = [DetallePedidoInline]