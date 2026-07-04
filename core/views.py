from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render
from .forms import MovimientoForm, SignUpForm
from .models import Categoria, CuentaBancaria, Familia, Movimiento, Usuario


def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.save()
            familia = Familia.objects.create(
                nombre=form.cleaned_data['nombre_familia'],
                codigo_invitacion=User.objects.make_random_password(length=16)
            )
            Usuario.objects.create(user=user, familia=familia)
            login(request, user)
            return redirect('dashboard')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/login.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard_view(request):
    usuario = get_object_or_404(Usuario, user=request.user)
    movimientos = Movimiento.objects.filter(familia=usuario.familia)
    saldo = 0
    ingresos = 0
    gastos = 0
    for movimiento in movimientos:
        if movimiento.tipo == 'ingreso':
            saldo += movimiento.monto
            ingresos += movimiento.monto
        else:
            saldo -= movimiento.monto
            gastos += movimiento.monto
    cuentas = CuentaBancaria.objects.filter(familia=usuario.familia)
    categorias = Categoria.objects.filter(familia=usuario.familia)
    return render(request, 'core/dashboard.html', {
        'movimientos': movimientos,
        'saldo': saldo,
        'ingresos': ingresos,
        'gastos': gastos,
        'cuentas': cuentas,
        'categorias': categorias,
    })


@login_required
def movimiento_crear(request):
    usuario = get_object_or_404(Usuario, user=request.user)
    if request.method == 'POST':
        form = MovimientoForm(request.POST)
        form.fields['cuenta'].queryset = CuentaBancaria.objects.filter(familia=usuario.familia)
        form.fields['categoria'].queryset = Categoria.objects.filter(familia=usuario.familia)
        if form.is_valid():
            movimiento = form.save(commit=False)
            movimiento.usuario = usuario
            movimiento.familia = usuario.familia
            movimiento.save()
            messages.success(request, 'Movimiento creado correctamente.')
            return redirect('dashboard')
    else:
        form = MovimientoForm()
        form.fields['cuenta'].queryset = CuentaBancaria.objects.filter(familia=usuario.familia)
        form.fields['categoria'].queryset = Categoria.objects.filter(familia=usuario.familia)
    return render(request, 'core/movimiento_form.html', {'form': form, 'titulo': 'Nuevo movimiento'})


@login_required
def movimiento_editar(request, pk):
    usuario = get_object_or_404(Usuario, user=request.user)
    movimiento = get_object_or_404(Movimiento, pk=pk, familia=usuario.familia)
    if request.method == 'POST':
        form = MovimientoForm(request.POST, instance=movimiento)
        form.fields['cuenta'].queryset = CuentaBancaria.objects.filter(familia=usuario.familia)
        form.fields['categoria'].queryset = Categoria.objects.filter(familia=usuario.familia)
        if form.is_valid():
            form.save()
            messages.success(request, 'Movimiento actualizado correctamente.')
            return redirect('dashboard')
    else:
        form = MovimientoForm(instance=movimiento)
        form.fields['cuenta'].queryset = CuentaBancaria.objects.filter(familia=usuario.familia)
        form.fields['categoria'].queryset = Categoria.objects.filter(familia=usuario.familia)
    return render(request, 'core/movimiento_form.html', {'form': form, 'titulo': 'Editar movimiento'})


@login_required
def movimiento_eliminar(request, pk):
    usuario = get_object_or_404(Usuario, user=request.user)
    movimiento = get_object_or_404(Movimiento, pk=pk, familia=usuario.familia)
    if request.method == 'POST':
        movimiento.delete()
        messages.success(request, 'Movimiento eliminado correctamente.')
        return redirect('dashboard')
    return render(request, 'core/movimiento_confirm_delete.html', {'movimiento': movimiento})
