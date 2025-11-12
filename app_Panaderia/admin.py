# app_Panaderia/admin.py
from django.contrib import admin
from .models import (
    Cliente,
    Proveedor,
    Empleado,
    Ingrediente,
    Producto,
    Receta,
    Venta,
    DetalleVenta
)

# ==========================================
# Registro para Cliente
# ==========================================
@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'telefono', 'email')
    search_fields = ('nombre', 'apellido', 'email', 'telefono')
    list_filter = ('apellido',) # Filtra por apellido si es necesario

# ==========================================
# Registro para Proveedor
# ==========================================
@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'contacto', 'telefono', 'email')
    search_fields = ('nombre', 'contacto', 'email')
    list_filter = ('nombre',) # Simple filtro por nombre

# ==========================================
# Registro para Empleado
# ==========================================
@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'rol', 'salario', 'fecha_contratacion', 'email')
    search_fields = ('nombre', 'apellido', 'rol', 'email')
    list_filter = ('rol', 'fecha_contratacion')
    date_hierarchy = 'fecha_contratacion' # Para navegación por fechas de contratación

# ==========================================
# Registro para Ingrediente
# ==========================================
@admin.register(Ingrediente)
class IngredienteAdmin(admin.ModelAdmin):
    list_display = ('nombre_ingrediente', 'unidad_medida', 'stock_actual', 'stock_minimo', 'id_proveedor')
    search_fields = ('nombre_ingrediente', 'id_proveedor__nombre') # Busca por nombre de ingrediente y nombre de proveedor
    list_filter = ('unidad_medida', 'id_proveedor')
    list_editable = ('stock_actual', 'stock_minimo') # Permite editar directamente en la lista

# ==========================================
# Registro para Producto
# ==========================================
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio_venta', 'stock', 'fecha_elaboracion', 'fecha_vencimiento')
    search_fields = ('nombre', 'descripcion')
    list_filter = ('fecha_elaboracion', 'fecha_vencimiento')
    date_hierarchy = 'fecha_elaboracion'
    list_editable = ('precio_venta', 'stock') # Permite editar directamente en la lista

# ==========================================
# Registro para Receta (Detalle de Ingrediente para un Producto)
# ==========================================
@admin.register(Receta)
class RecetaAdmin(admin.ModelAdmin):
    list_display = ('id_producto', 'id_ingrediente', 'cantidad_necesaria')
    search_fields = ('id_producto__nombre', 'id_ingrediente__nombre_ingrediente')
    list_filter = ('id_producto', 'id_ingrediente')
    # filter_horizontal ya no es necesario aquí porque Receta no tiene un ManyToManyField llamado 'ingredientes'.
    # Es un modelo intermedio entre Producto e Ingrediente.

# ==========================================
# Registro para Venta
# ==========================================
class DetalleVentaInline(admin.TabularInline): # Permite editar detalles de venta directamente en la vista de Venta
    model = DetalleVenta
    extra = 0 # No mostrar formularios vacíos adicionales por defecto
    fields = ('id_producto', 'cantidad', 'precio_unitario', 'subtotal')
    readonly_fields = ('precio_unitario', 'subtotal') # Estos campos se calculan automáticamente

@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ('id_venta', 'fecha_hora', 'id_cliente', 'id_empleado', 'total_venta', 'metodo_pago')
    search_fields = ('id_venta__exact', 'id_cliente__nombre', 'id_empleado__nombre') # Búsqueda por ID exacto, nombre de cliente/empleado
    list_filter = ('fecha_hora', 'metodo_pago', 'id_empleado')
    date_hierarchy = 'fecha_hora'
    readonly_fields = ('total_venta',) # El total se calcula por los detalles, no se edita directamente
    inlines = [DetalleVentaInline] # Muestra los detalles de venta en la misma página de edición de Venta

# ==========================================
# Registro para DetalleVenta (normalmente no se registra directamente si se usa con Inlines)
# ==========================================
# @admin.register(DetalleVenta)
# class DetalleVentaAdmin(admin.ModelAdmin):
#     list_display = ('id_detalle_venta', 'id_venta', 'id_producto', 'cantidad', 'precio_unitario', 'subtotal')
#     search_fields = ('id_venta__id_venta__exact', 'id_producto__nombre')
#     list_filter = ('id_producto',)