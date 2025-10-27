from django.db import models

# =======================================================
# 1. MODELO PROVEEDOR (Tabla "UNO" - Fuente de la relación)
# =======================================================
class Proveedor(models.Model):
    # Campos adaptados de tu imagen (int/nchar a tipos lógicos con default)
    id_provedor = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100, default='Sin Nombre')
    direccion = models.CharField(max_length=200, default='N/A')
    telefono = models.CharField(max_length=15, default='0000000000') # Numeric adaptado a CharField
    correo = models.EmailField(max_length=100, default='correo@ejemplo.com')
    tipoProducto = models.CharField(max_length=100, default='General')

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Proveedor"
        verbose_name_plural = "Proveedores"

# =======================================================
# 2. MODELO PRODUCTO (Tabla "MUCHOS" - Destino de la relación)
# =======================================================
class Producto(models.Model):
    # Clave primaria
    id_producto = models.AutoField(primary_key=True)

    # CLAVE FORÁNEA: Conexión con Proveedor (sustituye a id_provedor en la DB)
    proveedor = models.ForeignKey(
        Proveedor,
        on_delete=models.CASCADE, 
        related_name='productos', # Usamos 'productos' para acceder desde Proveedor.
        verbose_name='Proveedor'
    )

    # Campos restantes adaptados de tu imagen
    imagen_producto = models.ImageField(
        upload_to='img_productos/', 
        blank=True, 
        null=True,
        verbose_name='Imagen del Producto'
    )
    nombre = models.CharField(max_length=100, default='Producto')
    tipoProducto = models.CharField(max_length=100, default='Venta Libre')
    fechaCad = models.CharField(max_length=20, default='2025-12-31')
    precio = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    id_inventario = models.IntegerField(default=1)
    id_ventas = models.IntegerField(default=1)
    

    
    def __str__(self):
        return f"{self.nombre} (Prov: {self.proveedor.nombre})"

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"