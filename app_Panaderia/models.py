# app_Panaderia/models.py
from django.db import models

# ==========================================
# MODELO: Cliente (Nuevo, para FK en Venta)
# ==========================================
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100, blank=True, null=True)
    telefono = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    direccion = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'clientes'
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'

    def __str__(self):
        return f"{self.nombre} {self.apellido or ''}".strip()

# ==========================================
# MODELO: Proveedor (Nuevo, para FK en Ingrediente)
# ==========================================
class Proveedor(models.Model):
    nombre = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100, blank=True, null=True)
    telefono = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    direccion = models.TextField(blank=True, null=True)

    class Meta:
        db_table = 'proveedores'
        verbose_name = 'Proveedor'
        verbose_name_plural = 'Proveedores'

    def __str__(self):
        return self.nombre

# ==========================================
# MODELO: Empleado (Antes 'Rol', adaptado con tus campos)
# ==========================================
class Empleado(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100, blank=True, null=True)
    fecha_contratacion = models.DateField(blank=True, null=True)
    telefono = models.CharField(max_length=50, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    direccion = models.TextField(blank=True, null=True)
    salario = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    rol = models.CharField(max_length=100, blank=True, null=True)
    # La FK id_rol = models.ForeignKey(Rol, ...) se ha eliminado porque esta es la tabla de Rol/Empleado
    # Si quisieras un rol como un modelo aparte, necesitarías definir esa tabla 'Rol' primero.
    # Por ahora, 'rol' es un CharField.

    class Meta:
        db_table = 'empleados'
        verbose_name = 'Empleado'
        verbose_name_plural = 'Empleados'

    def __str__(self):
        return f"{self.nombre} {self.apellido or ''}".strip()

# ==========================================
# MODELO: Ingrediente (Adaptado de tus especificaciones)
# ==========================================
class Ingrediente(models.Model):
    id_ingredientes = models.AutoField(primary_key=True)
    nombre_ingrediente = models.CharField(max_length=200)
    unidad_medida = models.CharField(max_length=50, blank=True, null=True)
    stock_actual = models.PositiveIntegerField(default=0)
    stock_minimo = models.PositiveIntegerField(default=0)
    id_proveedor = models.ForeignKey(Proveedor, on_delete=models.SET_NULL, null=True, related_name='ingredientes')

    class Meta:
        db_table = 'ingredientes'
        verbose_name = 'Ingrediente'
        verbose_name_plural = 'Ingredientes'

    def __str__(self):
        return self.nombre_ingrediente

# ==========================================
# MODELO: Producto (Adaptado, ya que era una FK en Receta)
# ==========================================
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True, null=True)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0) # Añadido stock
    fecha_elaboracion = models.DateField(blank=True, null=True)
    fecha_vencimiento = models.DateField(blank=True, null=True)

    class Meta:
        db_table = 'productos'
        verbose_name = 'Producto'
        verbose_name_plural = 'Productos'

    def __str__(self):
        return f"{self.nombre} (${self.precio_venta})"

# ==========================================
# MODELO: Receta (Adaptado de tus especificaciones - Ahora es una M2M para Ingredientes/Productos)
# Nota: Tu "Receta" aquí parece ser un "Detalle de Receta",
# donde se especifica cuánto de un ingrediente va en un producto.
# Necesitamos una clase "Receta" que sea el encabezado de la receta.
# Por el momento, mantengo tu estructura tal cual, lo que implica que "Receta"
# es un ingrediente específico para un producto.

# Esta clase `Receta` se comportará como un "Ingrediente en Receta" o "Detalle de Receta"
# para un `Producto`. Si necesitas una `Receta` con varios `Ingredientes`,
# deberíamos redefinir esto, pero sigo tus modelos.
# ==========================================
class Receta(models.Model):
    id_receta = models.AutoField(primary_key=True)
    id_producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='recetas_detalles') # Renombrado related_name
    id_ingrediente = models.ForeignKey(Ingrediente, on_delete=models.CASCADE, related_name='recetas_usadas') # Renombrado related_name
    cantidad_necesaria = models.DecimalField(max_digits=10, decimal_places=3)

    class Meta:
        db_table = 'recetas'
        verbose_name = 'Receta (Ingrediente de Producto)'
        verbose_name_plural = 'Recetas (Ingredientes de Productos)'
        unique_together = (('id_producto', 'id_ingrediente'),)

    def __str__(self):
        return f"Receta para {self.id_producto.nombre}: {self.id_ingrediente.nombre_ingrediente} ({self.cantidad_necesaria})"

# ==========================================
# MODELO: Venta (Adaptado de tus especificaciones)
# ==========================================
class Venta(models.Model):
    METODOS_PAGO = (
        ('efectivo', 'Efectivo'),
        ('tarjeta', 'Tarjeta'),
        ('transferencia', 'Transferencia'),
        ('otro', 'Otro'),
    )

    id_venta = models.AutoField(primary_key=True)
    id_cliente = models.ForeignKey(Cliente, on_delete=models.SET_NULL, null=True, related_name='ventas')
    id_empleado = models.ForeignKey(Empleado, on_delete=models.SET_NULL, null=True, related_name='ventas')
    fecha_hora = models.DateTimeField(auto_now_add=True)
    total_venta = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    metodo_pago = models.CharField(max_length=50, choices=METODOS_PAGO, default='efectivo')

    class Meta:
        db_table = 'ventas'
        verbose_name = 'Venta'
        verbose_name_plural = 'Ventas'

    def __str__(self):
        return f"Venta #{self.id_venta} - {self.fecha_hora.strftime('%Y-%m-%d %H:%M:%S')}"

# ==========================================
# MODELO: DetalleVenta (Adaptado de tus especificaciones)
# ==========================================
class DetalleVenta(models.Model):
    id_detalle_venta = models.AutoField(primary_key=True)
    id_venta = models.ForeignKey(Venta, on_delete=models.CASCADE, related_name='detalles')
    id_producto = models.ForeignKey(Producto, on_delete=models.SET_NULL, null=True, related_name='detalles_venta')
    cantidad = models.PositiveIntegerField(default=1)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        db_table = 'detalle_ventas'
        verbose_name = 'Detalle de Venta'
        verbose_name_plural = 'Detalles de Ventas'

    def __str__(self):
        return f"Detalle {self.id_detalle_venta} (Venta {self.id_venta_id})"