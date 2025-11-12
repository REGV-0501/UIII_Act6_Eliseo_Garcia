# app_Panaderia/views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente, Proveedor, Empleado, Ingrediente, Producto, Receta, Venta, DetalleVenta
from django.utils import timezone
from django.db.models import Sum # Necesario para calcular total_venta

# --- Vistas Generales ---
def inicio_panaderia(request):
    now = timezone.now()
    return render(request, 'inicio.html', {'now': now})

# --- Vistas para Cliente ---
def agregar_cliente(request):
    if request.method == 'POST':
        cliente = Cliente(
            nombre=request.POST.get('nombre', '').strip(),
            apellido=request.POST.get('apellido', '').strip() or None,
            telefono=request.POST.get('telefono', '').strip() or None,
            email=request.POST.get('email', '').strip() or None,
            direccion=request.POST.get('direccion', '').strip() or None,
        )
        cliente.save()
        return redirect('ver_clientes')
    return render(request, 'clientes/agregar_cliente.html')

def ver_clientes(request):
    clientes = Cliente.objects.all().order_by('nombre')
    return render(request, 'clientes/ver_clientes.html', {'clientes': clientes})

def actualizar_cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        cliente.nombre = request.POST.get('nombre', cliente.nombre).strip()
        cliente.apellido = request.POST.get('apellido', cliente.apellido).strip() or None
        cliente.telefono = request.POST.get('telefono', cliente.telefono).strip() or None
        cliente.email = request.POST.get('email', cliente.email).strip() or None
        cliente.direccion = request.POST.get('direccion', cliente.direccion).strip() or None
        cliente.save()
        return redirect('ver_clientes')
    return render(request, 'clientes/actualizar_cliente.html', {'cliente': cliente})

def borrar_cliente(request, pk):
    cliente = get_object_or_404(Cliente, pk=pk)
    if request.method == 'POST':
        cliente.delete()
        return redirect('ver_clientes')
    return render(request, 'clientes/borrar_cliente.html', {'cliente': cliente})

# --- Vistas para Proveedor ---
def agregar_proveedor(request):
    if request.method == 'POST':
        proveedor = Proveedor(
            nombre=request.POST.get('nombre', '').strip(),
            contacto=request.POST.get('contacto', '').strip() or None,
            telefono=request.POST.get('telefono', '').strip() or None,
            email=request.POST.get('email', '').strip() or None,
            direccion=request.POST.get('direccion', '').strip() or None,
        )
        proveedor.save()
        return redirect('ver_proveedores')
    return render(request, 'proveedores/agregar_proveedor.html')

def ver_proveedores(request):
    proveedores = Proveedor.objects.all().order_by('nombre')
    return render(request, 'proveedores/ver_proveedores.html', {'proveedores': proveedores})

def actualizar_proveedor(request, pk):
    proveedor = get_object_or_404(Proveedor, pk=pk)
    if request.method == 'POST':
        proveedor.nombre = request.POST.get('nombre', proveedor.nombre).strip()
        proveedor.contacto = request.POST.get('contacto', proveedor.contacto).strip() or None
        proveedor.telefono = request.POST.get('telefono', proveedor.telefono).strip() or None
        proveedor.email = request.POST.get('email', proveedor.email).strip() or None
        proveedor.direccion = request.POST.get('direccion', proveedor.direccion).strip() or None
        proveedor.save()
        return redirect('ver_proveedores')
    return render(request, 'proveedores/actualizar_proveedor.html', {'proveedor': proveedor})

def borrar_proveedor(request, pk):
    proveedor = get_object_or_404(Proveedor, pk=pk)
    if request.method == 'POST':
        proveedor.delete()
        return redirect('ver_proveedores')
    return render(request, 'proveedores/borrar_proveedor.html', {'proveedor': proveedor})

# --- Vistas para Empleado (Antes Rol) ---
def agregar_empleado(request):
    if request.method == 'POST':
        empleado = Empleado(
            nombre=request.POST.get('nombre', '').strip(),
            apellido=request.POST.get('apellido', '').strip() or None,
            fecha_contratacion=request.POST.get('fecha_contratacion') or None,
            telefono=request.POST.get('telefono', '').strip() or None,
            email=request.POST.get('email', '').strip() or None,
            direccion=request.POST.get('direccion', '').strip() or None,
            salario=request.POST.get('salario') or 0,
            rol=request.POST.get('rol', '').strip() or None,
        )
        empleado.save()
        return redirect('ver_empleados')
    return render(request, 'empleados/agregar_empleado.html')

def ver_empleados(request):
    empleados = Empleado.objects.all().order_by('nombre')
    return render(request, 'empleados/ver_empleados.html', {'empleados': empleados})

def actualizar_empleado(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        empleado.nombre = request.POST.get('nombre', empleado.nombre).strip()
        empleado.apellido = request.POST.get('apellido', empleado.apellido).strip() or None
        empleado.fecha_contratacion = request.POST.get('fecha_contratacion', empleado.fecha_contratacion) or None
        empleado.telefono = request.POST.get('telefono', empleado.telefono).strip() or None
        empleado.email = request.POST.get('email', empleado.email).strip() or None
        empleado.direccion = request.POST.get('direccion', empleado.direccion).strip() or None
        empleado.salario = request.POST.get('salario', empleado.salario) or 0
        empleado.rol = request.POST.get('rol', empleado.rol).strip() or None
        empleado.save()
        return redirect('ver_empleados')
    return render(request, 'empleados/actualizar_empleado.html', {'empleado': empleado})

def borrar_empleado(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        empleado.delete()
        return redirect('ver_empleados')
    return render(request, 'empleados/borrar_empleado.html', {'empleado': empleado})

# --- Vistas para Ingrediente ---
def agregar_ingrediente(request):
    proveedores = Proveedor.objects.all().order_by('nombre')
    if request.method == 'POST':
        id_proveedor = request.POST.get('id_proveedor')
        proveedor = get_object_or_404(Proveedor, pk=id_proveedor) if id_proveedor else None
        ingrediente = Ingrediente(
            nombre_ingrediente=request.POST.get('nombre_ingrediente', '').strip(),
            unidad_medida=request.POST.get('unidad_medida', '').strip() or None,
            stock_actual=request.POST.get('stock_actual') or 0,
            stock_minimo=request.POST.get('stock_minimo') or 0,
            id_proveedor=proveedor,
        )
        ingrediente.save()
        return redirect('ver_ingredientes')
    return render(request, 'ingredientes/agregar_ingrediente.html', {'proveedores': proveedores})

def ver_ingredientes(request):
    ingredientes = Ingrediente.objects.all().order_by('nombre_ingrediente')
    return render(request, 'ingredientes/ver_ingredientes.html', {'ingredientes': ingredientes})

def actualizar_ingrediente(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)
    proveedores = Proveedor.objects.all().order_by('nombre')
    if request.method == 'POST':
        id_proveedor = request.POST.get('id_proveedor')
        proveedor = get_object_or_404(Proveedor, pk=id_proveedor) if id_proveedor else None

        ingrediente.nombre_ingrediente = request.POST.get('nombre_ingrediente', ingrediente.nombre_ingrediente).strip()
        ingrediente.unidad_medida = request.POST.get('unidad_medida', ingrediente.unidad_medida).strip() or None
        ingrediente.stock_actual = request.POST.get('stock_actual', ingrediente.stock_actual) or 0
        ingrediente.stock_minimo = request.POST.get('stock_minimo', ingrediente.stock_minimo) or 0
        ingrediente.id_proveedor = proveedor
        ingrediente.save()
        return redirect('ver_ingredientes')
    return render(request, 'ingredientes/actualizar_ingrediente.html', {'ingrediente': ingrediente, 'proveedores': proveedores})

def borrar_ingrediente(request, pk):
    ingrediente = get_object_or_404(Ingrediente, pk=pk)
    if request.method == 'POST':
        ingrediente.delete()
        return redirect('ver_ingredientes')
    return render(request, 'ingredientes/borrar_ingrediente.html', {'ingrediente': ingrediente})

# --- Vistas para Producto ---
def agregar_producto(request):
    if request.method == 'POST':
        producto = Producto(
            nombre=request.POST.get('nombre', '').strip(),
            descripcion=request.POST.get('descripcion', '').strip() or None,
            precio_venta=request.POST.get('precio_venta') or 0,
            stock=request.POST.get('stock') or 0,
            fecha_elaboracion=request.POST.get('fecha_elaboracion') or None,
            fecha_vencimiento=request.POST.get('fecha_vencimiento') or None,
        )
        producto.save()
        return redirect('ver_productos')
    return render(request, 'productos/agregar_producto.html')

def ver_productos(request):
    productos = Producto.objects.all().order_by('nombre')
    return render(request, 'productos/ver_productos.html', {'productos': productos})

def actualizar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.nombre = request.POST.get('nombre', producto.nombre).strip()
        producto.descripcion = request.POST.get('descripcion', producto.descripcion).strip() or None
        producto.precio_venta = request.POST.get('precio_venta', producto.precio_venta) or 0
        producto.stock = request.POST.get('stock', producto.stock) or 0
        producto.fecha_elaboracion = request.POST.get('fecha_elaboracion', producto.fecha_elaboracion) or None
        producto.fecha_vencimiento = request.POST.get('fecha_vencimiento', producto.fecha_vencimiento) or None
        producto.save()
        return redirect('ver_productos')
    return render(request, 'productos/actualizar_producto.html', {'producto': producto})

def borrar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
        return redirect('ver_productos')
    return render(request, 'productos/borrar_producto.html', {'producto': producto})

# --- Vistas para Receta (Detalle de Ingrediente para un Producto) ---
def agregar_receta(request):
    productos = Producto.objects.all().order_by('nombre')
    ingredientes = Ingrediente.objects.all().order_by('nombre_ingrediente')
    if request.method == 'POST':
        id_producto = request.POST.get('id_producto')
        id_ingrediente = request.POST.get('id_ingrediente')
        producto = get_object_or_404(Producto, pk=id_producto) if id_producto else None
        ingrediente = get_object_or_404(Ingrediente, pk=id_ingrediente) if id_ingrediente else None

        receta = Receta(
            id_producto=producto,
            id_ingrediente=ingrediente,
            cantidad_necesaria=request.POST.get('cantidad_necesaria') or 0,
        )
        receta.save()
        return redirect('ver_recetas')
    return render(request, 'recetas/agregar_receta.html', {'productos': productos, 'ingredientes': ingredientes})

def ver_recetas(request):
    recetas = Receta.objects.all().order_by('id_producto__nombre')
    return render(request, 'recetas/ver_recetas.html', {'recetas': recetas})

def actualizar_receta(request, pk):
    receta = get_object_or_404(Receta, pk=pk)
    productos = Producto.objects.all().order_by('nombre')
    ingredientes = Ingrediente.objects.all().order_by('nombre_ingrediente')
    if request.method == 'POST':
        id_producto = request.POST.get('id_producto')
        id_ingrediente = request.POST.get('id_ingrediente')
        receta.id_producto = get_object_or_404(Producto, pk=id_producto) if id_producto else None
        receta.id_ingrediente = get_object_or_404(Ingrediente, pk=id_ingrediente) if id_ingrediente else None
        receta.cantidad_necesaria = request.POST.get('cantidad_necesaria', receta.cantidad_necesaria) or 0
        receta.save()
        return redirect('ver_recetas')
    return render(request, 'recetas/actualizar_receta.html', {'receta': receta, 'productos': productos, 'ingredientes': ingredientes})

def borrar_receta(request, pk):
    receta = get_object_or_404(Receta, pk=pk)
    if request.method == 'POST':
        receta.delete()
        return redirect('ver_recetas')
    return render(request, 'recetas/borrar_receta.html', {'receta': receta})

# --- Vistas para Venta ---
def agregar_venta(request):
    clientes = Cliente.objects.all().order_by('nombre')
    empleados = Empleado.objects.all().order_by('nombre')
    if request.method == 'POST':
        id_cliente = request.POST.get('id_cliente')
        id_empleado = request.POST.get('id_empleado')
        metodo_pago = request.POST.get('metodo_pago')

        cliente = get_object_or_404(Cliente, pk=id_cliente) if id_cliente else None
        empleado = get_object_or_404(Empleado, pk=id_empleado) if id_empleado else None

        venta = Venta(
            id_cliente=cliente,
            id_empleado=empleado,
            metodo_pago=metodo_pago,
            # fecha_hora se auto_now_add
            total_venta=0 # Se actualizará al agregar detalles
        )
        venta.save()
        return redirect('detalle_venta', pk=venta.id_venta) # Redirige a agregar detalles
    return render(request, 'ventas/agregar_venta.html', {'clientes': clientes, 'empleados': empleados, 'metodos_pago': Venta.METODOS_PAGO})

def ver_ventas(request):
    ventas = Venta.objects.all().order_by('-fecha_hora')
    return render(request, 'ventas/ver_ventas.html', {'ventas': ventas})

def actualizar_venta(request, pk):
    venta = get_object_or_404(Venta, pk=pk)
    clientes = Cliente.objects.all().order_by('nombre')
    empleados = Empleado.objects.all().order_by('nombre')
    if request.method == 'POST':
        id_cliente = request.POST.get('id_cliente')
        id_empleado = request.POST.get('id_empleado')
        venta.id_cliente = get_object_or_404(Cliente, pk=id_cliente) if id_cliente else None
        venta.id_empleado = get_object_or_404(Empleado, pk=id_empleado) if id_empleado else None
        venta.metodo_pago = request.POST.get('metodo_pago', venta.metodo_pago)
        venta.save()
        return redirect('ver_ventas')
    return render(request, 'ventas/actualizar_venta.html', {'venta': venta, 'clientes': clientes, 'empleados': empleados, 'metodos_pago': Venta.METODOS_PAGO})

def borrar_venta(request, pk):
    venta = get_object_or_404(Venta, pk=pk)
    if request.method == 'POST':
        venta.delete()
        return redirect('ver_ventas')
    return render(request, 'ventas/borrar_venta.html', {'venta': venta})

# --- Vistas para DetalleVenta ---
def detalle_venta(request, pk):
    venta = get_object_or_404(Venta, pk=pk)
    detalles = venta.detalles.all()
    productos_disponibles = Producto.objects.all().order_by('nombre')

    if request.method == 'POST':
        id_producto = request.POST.get('id_producto')
        cantidad = int(request.POST.get('cantidad', 1))
        producto = get_object_or_404(Producto, pk=id_producto) if id_producto else None

        if producto:
            precio_unitario = producto.precio_venta
            subtotal = precio_unitario * cantidad
            detalle = DetalleVenta(
                id_venta=venta,
                id_producto=producto,
                cantidad=cantidad,
                precio_unitario=precio_unitario,
                subtotal=subtotal
            )
            detalle.save()
            # Actualizar el total de la venta
            venta.total_venta = venta.detalles.aggregate(Sum('subtotal'))['subtotal__sum'] or 0
            venta.save()
        return redirect('detalle_venta', pk=venta.id_venta)
    return render(request, 'ventas/detalle_venta.html', {
        'venta': venta,
        'detalles': detalles,
        'productos_disponibles': productos_disponibles
    })

def borrar_detalle_venta(request, venta_pk, detalle_pk):
    detalle = get_object_or_404(DetalleVenta, pk=detalle_pk, id_venta__pk=venta_pk)
    venta = detalle.id_venta
    if request.method == 'POST':
        detalle.delete()
        # Recalcular el total de la venta
        venta.total_venta = venta.detalles.aggregate(Sum('subtotal'))['subtotal__sum'] or 0
        venta.save()
        return redirect('detalle_venta', pk=venta_pk)
    return render(request, 'ventas/borrar_detalle_venta.html', {'detalle': detalle, 'venta': venta})