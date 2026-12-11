from django.db import models
from django.contrib.auth.models import User

class Producto(models.Model):
    # ... (tu código actual de Producto)
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    categoria = models.CharField(max_length=20)
    imagen = models.ImageField(upload_to='productos/')
    es_best_seller = models.BooleanField(default=False)

    def __str__(self):
        return self.nombre

# NUEVOS MODELOS PARA EL CARRITO Y PEDIDOS

class Pedido(models.Model):
    ESTADOS = [
        ('pendiente', 'Pendiente de Pago'),
        ('procesando', 'Procesando / Preparando'),
        ('enviado', 'Enviado'),
        ('entregado', 'Entregado'),
        ('cancelado', 'Cancelado'),
    ]
    
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pedidos')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    estado = models.CharField(max_length=20, choices=ESTADOS, default='pendiente')
    total = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    # Puedes agregar dirección, teléfono, etc. aquí luego

    def __str__(self):
        return f"Pedido #{self.id} - {self.usuario.username}"

class DetallePedido(models.Model):
    pedido = models.ForeignKey(Pedido, related_name='detalles', on_delete=models.CASCADE)
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)

    def subtotal(self):
        return self.cantidad * self.precio_unitario