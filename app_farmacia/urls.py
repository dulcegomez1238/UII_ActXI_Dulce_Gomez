from django.urls import path
from . import views

app_name = 'app_farmacia'

urlpatterns = [
    # Proveedores (Sustituye a Artista)
    path('', views.listar_proveedores, name='listar_proveedores'),
    path('proveedor/crear/', views.crear_proveedor, name='crear_proveedor'),
    path('proveedor/<int:provedor_id>/', views.detalle_proveedor, name='detalle_proveedor'),
    
    # Productos (Sustituye a Canción)
    path('producto/crear/', views.crear_producto, name='crear_producto'),
    path('proveedor/<int:provedor_id>/confirmar_borrar/', views.confirmar_borrado_proveedor, name='confirmar_borrado_proveedor'),     
    path('proveedor/<int:provedor_id>/borrar/', views.borrar_proveedor, name='borrar_proveedor'),
]