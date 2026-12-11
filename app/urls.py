from django.urls import path, include
from . import views

urlpatterns = [
    # Portada principal
    path('', views.home, name='home'), 
    
    # La tienda completa (¡Esta es la que falta!)
    path('tienda/', views.tienda, name='tienda'), 
    
    # Carrito
    path('carrito/', views.ver_carrito, name='ver_carrito'),
    path('carrito/agregar/<int:producto_id>/', views.agregar_al_carrito, name='agregar_al_carrito'),
    path('carrito/actualizar/<int:producto_id>/<str:accion>/', views.actualizar_carrito, name='actualizar_carrito'),
    
    # Autenticación
    path('registro/', views.registro, name='registro'),
    path('accounts/', include('django.contrib.auth.urls')), # Rutas de login/logout
    
    # Compras y Seguimiento
    path('comprar/', views.procesar_compra, name='procesar_compra'),
    path('seguimiento/', views.seguimiento, name='seguimiento'),
]