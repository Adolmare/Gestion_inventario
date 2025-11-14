from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from .forms import RegisterForm, LoginForm, ProductoForm, ServicioForm
from .models import Producto, Servicio

def is_admin(user):
    return user.is_authenticated and user.role == 'admin'

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registro exitoso, ya puede iniciar sesión.")
            return redirect('login')
        else:
            messages.error(request, "Error en el registro, verifique los datos.")
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Bienvenido {user.username}!")
            return redirect('home')
        else:
            messages.error(request, "Credenciales incorrectas.")
    else:
        form = LoginForm()
    return render(request, 'login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "Sesión cerrada.")
    return redirect('login')

@login_required
def home(request):
    return render(request, 'home.html')

# Productos

@login_required
def producto_list(request):
    productos = Producto.objects.all()
    return render(request, 'producto_list.html', {'productos': productos})

@login_required
@user_passes_test(is_admin)
def producto_create(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Producto creado correctamente.")
            return redirect('producto_list')
        else:
            messages.error(request, "Error al crear producto.")
    else:
        form = ProductoForm()
    return render(request, 'producto_form.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def producto_edit(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = ProductoForm(request.POST, instance=producto)
        if form.is_valid():
            form.save()
            messages.success(request, "Producto actualizado.")
            return redirect('producto_list')
        else:
            messages.error(request, "Error al actualizar producto.")
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'producto_form.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def producto_delete(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        producto.delete()
        messages.success(request, "Producto eliminado.")
        return redirect('producto_list')
    return render(request, 'confirm_delete.html', {'object': producto})

# Servicios

@login_required
def servicio_list(request):
    servicios = Servicio.objects.all()
    return render(request, 'servicio_list.html', {'servicios': servicios})

@login_required
@user_passes_test(is_admin)
def servicio_create(request):
    if request.method == 'POST':
        form = ServicioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Servicio creado correctamente.")
            return redirect('servicio_list')
        else:
            messages.error(request, "Error al crear servicio.")
    else:
        form = ServicioForm()
    return render(request, 'servicio_form.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def servicio_edit(request, pk):
    servicio = get_object_or_404(Servicio, pk=pk)
    if request.method == 'POST':
        form = ServicioForm(request.POST, instance=servicio)
        if form.is_valid():
            form.save()
            messages.success(request, "Servicio actualizado.")
            return redirect('servicio_list')
        else:
            messages.error(request, "Error al actualizar servicio.")
    else:
        form = ServicioForm(instance=servicio)
    return render(request, 'servicio_form.html', {'form': form})

@login_required
@user_passes_test(is_admin)
def servicio_delete(request, pk):
    servicio = get_object_or_404(Servicio, pk=pk)
    if request.method == 'POST':
        servicio.delete()
        messages.success(request, "Servicio eliminado.")
        return redirect('servicio_list')
    return render(request, 'confirm_delete.html', {'object': servicio})

# Reportes simples

@login_required
def reportes(request):
    productos = Producto.objects.all()
    servicios = Servicio.objects.all()
    total_productos = productos.count()
    total_servicios = servicios.count()
    total_stock = sum([p.cantidad for p in productos])
    return render(request, 'reportes.html', {
        'total_productos': total_productos,
        'total_servicios': total_servicios,
        'total_stock': total_stock,
        'productos': productos,
        'servicios': servicios,
    })