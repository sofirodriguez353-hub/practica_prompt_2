from django.contrib import admin
from .models import Familia, Usuario, CuentaBancaria, Categoria, Movimiento

@admin.register(Familia)
class FamiliaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'codigo_invitacion', 'created_at']

@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ['user', 'familia', 'telefono', 'created_at']

@admin.register(CuentaBancaria)
class CuentaBancariaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'banco', 'tipo_cuenta', 'moneda', 'saldo_inicial', 'familia']

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'tipo', 'familia']

@admin.register(Movimiento)
class MovimientoAdmin(admin.ModelAdmin):
    list_display = ['cuenta', 'categoria', 'usuario', 'familia', 'tipo', 'monto', 'fecha']
    list_filter = ['tipo', 'familia', 'categoria']
    search_fields = ['descripcion']
