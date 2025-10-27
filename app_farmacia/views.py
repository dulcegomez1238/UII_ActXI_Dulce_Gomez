from django.shortcuts import render, get_object_or_404, redirect
from .models import Proveedor, Producto
from .forms import ProveedorForm, ProductoForm

# =======================================================
# VISTAS PARA PROVEEDOR (Lista y Detalle - Sustituye a Artista)
# =======================================================

def listar_proveedores(request):
    proveedores = Proveedor.objects.all()
    # Usaremos 'farmacia/listar_proveedores.html'
    return render(request, 'farmacia/listar_proveedores.html', {'proveedores': proveedores})

def detalle_proveedor(request, provedor_id):
    proveedor = get_object_or_404(Proveedor, pk=provedor_id)
    # Aquí accedemos a los productos relacionados: proveedor.productos.all
    productos = proveedor.productos.all() 
    # Usaremos 'farmacia/detalle_proveedor.html'
    return render(request, 'farmacia/detalle_proveedor.html', {'proveedor': proveedor, 'productos': productos})

def crear_proveedor(request):
    if request.method == 'POST':
        form = ProveedorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('app_farmacia:listar_proveedores')
    else:
        form = ProveedorForm()
    # Usaremos 'farmacia/formulario.html'
    return render(request, 'farmacia/formulario.html', {'form': form, 'titulo': 'Crear Proveedor'})


# =======================================================
# VISTAS PARA PRODUCTO (Sustituye a Canción)
# =======================================================

# app_farmacia/views.py (Solo la función crear_producto)

def crear_producto(request):
    """Permite crear un nuevo producto."""
    if request.method == 'POST':
        # NOTA CLAVE: Pasamos request.FILES para manejar la imagen
        form = ProductoForm(request.POST, request.FILES) 
        if form.is_valid():
            producto = form.save()
            return redirect('app_farmacia:detalle_proveedor', provedor_id=producto.proveedor.pk) 
    else:
        form = ProductoForm()
    return render(request, 'farmacia/formulario.html', {'form': form, 'titulo': 'Crear Producto'})

# app_farmacia/views.py (Agregar estas funciones)

# ... (El resto de tus vistas) ...

def confirmar_borrado_proveedor(request, provedor_id):
    """Muestra la página de confirmación para borrar un proveedor."""
    proveedor = get_object_or_404(Proveedor, pk=provedor_id)
    return render(request, 'farmacia/confirmar_borrar_proveedor.html', {'proveedor': proveedor})

def borrar_proveedor(request, provedor_id):
    """Ejecuta la acción de borrado."""
    proveedor = get_object_or_404(Proveedor, pk=provedor_id)
    if request.method == 'POST':
        proveedor.delete()
        # Redirige a la lista principal después de borrar
        return redirect('app_farmacia:listar_proveedores')
    # Si alguien intenta acceder por GET, lo mandamos a la página de confirmación
    return redirect('app_farmacia:confirmar_borrado_proveedor', provedor_id=provedor_id)