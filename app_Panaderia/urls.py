# app_Panaderia/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio_panaderia, name='inicio_panaderia'),

    # Rutas para Clientes
    path('clientes/agregar/', views.agregar_cliente, name='agregar_cliente'),
    path('clientes/', views.ver_clientes, name='ver_clientes'),
    path('clientes/editar/<int:pk>/', views.actualizar_cliente, name='actualizar_cliente'),
    path('clientes/borrar/<int:pk>/', views.borrar_cliente, name='borrar_cliente'),

    # Rutas para Proveedores
    path('proveedores/agregar/', views.agregar_proveedor, name='agregar_proveedor'),
    path('proveedores/', views.ver_proveedores, name='ver_proveedores'),
    path('proveedores/editar/<int:pk>/', views.actualizar_proveedor, name='actualizar_proveedor'),
    path('proveedores/borrar/<int:pk>/', views.borrar_proveedor, name='borrar_proveedor'),

    # Rutas para Empleados
    path('empleados/agregar/', views.agregar_empleado, name='agregar_empleado'),
    path('empleados/', views.ver_empleados, name='ver_empleados'),
    path('empleados/editar/<int:pk>/', views.actualizar_empleado, name='actualizar_empleado'),
    path('empleados/borrar/<int:pk>/', views.borrar_empleado, name='borrar_empleado'),

    # Rutas para Ingredientes
    path('ingredientes/agregar/', views.agregar_ingrediente, name='agregar_ingrediente'),
    path('ingredientes/', views.ver_ingredientes, name='ver_ingredientes'),
    path('ingredientes/editar/<int:pk>/', views.actualizar_ingrediente, name='actualizar_ingrediente'),
    path('ingredientes/borrar/<int:pk>/', views.borrar_ingrediente, name='borrar_ingrediente'),

    # Rutas para Productos
    path('productos/agregar/', views.agregar_producto, name='agregar_producto'),
    path('productos/', views.ver_productos, name='ver_productos'),
    path('productos/editar/<int:pk>/', views.actualizar_producto, name='actualizar_producto'),
    path('productos/borrar/<int:pk>/', views.borrar_producto, name='borrar_producto'),

    # Rutas para Recetas (Detalles de Ingrediente para Producto)
    path('recetas/agregar/', views.agregar_receta, name='agregar_receta'),
    path('recetas/', views.ver_recetas, name='ver_recetas'),
    path('recetas/editar/<int:pk>/', views.actualizar_receta, name='actualizar_receta'),
    path('recetas/borrar/<int:pk>/', views.borrar_receta, name='borrar_receta'),

    # Rutas para Ventas
    path('ventas/agregar/', views.agregar_venta, name='agregar_venta'),
    path('ventas/', views.ver_ventas, name='ver_ventas'),
    path('ventas/editar/<int:pk>/', views.actualizar_venta, name='actualizar_venta'),
    path('ventas/borrar/<int:pk>/', views.borrar_venta, name='borrar_venta'),
    path('ventas/<int:pk>/', views.detalle_venta, name='detalle_venta'), # Para ver/agregar detalles a una venta

    # Rutas para DetalleVenta
    path('ventas/<int:venta_pk>/detalle/<int:detalle_pk>/borrar/', views.borrar_detalle_venta, name='borrar_detalle_venta'),
]