from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Producto, Pedido, DetallePedido
from decimal import Decimal

# ==========================================
# VISTAS DE LA TIENDA Y PORTADA
# ==========================================

def home(request):
    """Página principal (Landing page con el Hero y Shop the Look)"""
    best_sellers = Producto.objects.filter(es_best_seller=True)[:4]
    
    # Calcular total del carrito para mostrar en el header
    carrito = request.session.get('carrito', {})
    total_carrito = Decimal('0.00')
    for prod_id, cantidad in carrito.items():
        producto = Producto.objects.filter(id=int(prod_id)).first()
        if producto:
            total_carrito += producto.precio * cantidad

    return render(request, 'app/home.html', {
        'best_sellers': best_sellers,
        'total_carrito': total_carrito,
    })

def tienda(request):
    """Página con todos los productos"""
    productos = Producto.objects.all()
    
    carrito = request.session.get('carrito', {})
    total_carrito = Decimal('0.00')
    for prod_id, cantidad in carrito.items():
        producto = Producto.objects.filter(id=int(prod_id)).first()
        if producto:
            total_carrito += producto.precio * cantidad

    return render(request, 'app/tienda.html', {
        'productos': productos,
        'total_carrito': total_carrito,
    })

# ==========================================
# VISTAS DEL CARRITO
# ==========================================

def agregar_al_carrito(request, producto_id):
    """Añade un producto al carrito en la sesión"""
    if request.method == 'POST':
        producto = get_object_or_404(Producto, id=producto_id)
        carrito = request.session.get('carrito', {})
        
        producto_id_str = str(producto_id)
        if producto_id_str in carrito:
            carrito[producto_id_str] += 1
        else:
            carrito[producto_id_str] = 1
            
        request.session['carrito'] = carrito
        request.session.modified = True
        
    return redirect(request.META.get('HTTP_REFERER', 'home')) # Vuelve a donde estaba

def actualizar_carrito(request, producto_id, accion):
    """Aumenta, disminuye o elimina un producto del carrito"""
    carrito = request.session.get('carrito', {})
    producto_id_str = str(producto_id)
    
    if producto_id_str in carrito:
        if accion == 'aumentar':
            carrito[producto_id_str] += 1
        elif accion == 'disminuir':
            carrito[producto_id_str] -= 1
            if carrito[producto_id_str] <= 0:
                del carrito[producto_id_str]
        elif accion == 'eliminar':
             del carrito[producto_id_str]
             
        request.session['carrito'] = carrito
        request.session.modified = True
        
    return redirect('ver_carrito')

def ver_carrito(request):
    """Devuelve el HTML del contenido del carrito (para el Aside AJAX)"""
    carrito = request.session.get('carrito', {})
    items_carrito = []
    total = Decimal('0.00')
    
    for prod_id, cantidad in carrito.items():
        producto = Producto.objects.filter(id=int(prod_id)).first()
        if producto:
            subtotal = producto.precio * cantidad
            total += subtotal
            items_carrito.append({
                'producto': producto,
                'cantidad': cantidad,
                'subtotal': subtotal
            })
            
    return render(request, 'app/carrito_aside.html', {'items_carrito': items_carrito, 'total': total})

# ==========================================
# VISTAS DE AUTENTICACIÓN Y USUARIO
# ==========================================

def registro(request):
    """Registro de nuevos usuarios"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'app/registro.html', {'form': form})

# ==========================================
# VISTAS DE COMPRA Y SEGUIMIENTO
# ==========================================

@login_required
def procesar_compra(request):
    """Muestra el resumen y crea el pedido al confirmar"""
    carrito = request.session.get('carrito', {})
    if not carrito:
        return redirect('home')
        
    if request.method == 'POST':
        # Crear el pedido en estado pendiente
        total = Decimal('0.00')
        pedido = Pedido.objects.create(usuario=request.user, estado='pendiente')
        
        # Guardar los detalles
        for prod_id, cantidad in carrito.items():
            producto = Producto.objects.get(id=int(prod_id))
            subtotal = producto.precio * cantidad
            total += subtotal
            DetallePedido.objects.create(
                pedido=pedido, 
                producto=producto, 
                cantidad=cantidad, 
                precio_unitario=producto.precio
            )
            
        pedido.total = total
        pedido.save()
        
        # Vaciar el carrito después de comprar
        request.session['carrito'] = {}
        request.session.modified = True
        
        return redirect('seguimiento')
        
    return render(request, 'app/confirmar_compra.html')

@login_required
def seguimiento(request):
    """Muestra el historial de pedidos del usuario"""
    pedidos = Pedido.objects.filter(usuario=request.user).order_by('-fecha_creacion')
    
    carrito = request.session.get('carrito', {})
    total_carrito = Decimal('0.00')
    for prod_id, cantidad in carrito.items():
        producto = Producto.objects.filter(id=int(prod_id)).first()
        if producto:
            total_carrito += producto.precio * cantidad

    return render(request, 'app/seguimiento.html', {
        'pedidos': pedidos,
        'total_carrito': total_carrito
    })