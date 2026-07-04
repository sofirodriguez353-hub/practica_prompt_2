from django.conf import settings
from django.db import models
from django.utils import timezone


class Familia(models.Model):
    nombre = models.CharField(max_length=100)
    codigo_invitacion = models.CharField(max_length=32, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Usuario(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='usuario')
    familia = models.ForeignKey(Familia, on_delete=models.SET_NULL, null=True, blank=True, related_name='miembros')
    telefono = models.CharField(max_length=20, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username


class CuentaBancaria(models.Model):
    TIPOS_CUENTA = [
        ('corriente', 'Corriente'),
        ('ahorros', 'Ahorros'),
        ('tarjeta', 'Tarjeta'),
        ('otro', 'Otro'),
    ]

    nombre = models.CharField(max_length=100)
    banco = models.CharField(max_length=100, blank=True)
    tipo_cuenta = models.CharField(max_length=20, choices=TIPOS_CUENTA, default='corriente')
    moneda = models.CharField(max_length=10, default='EUR')
    saldo_inicial = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    familia = models.ForeignKey(Familia, on_delete=models.CASCADE, related_name='cuentas')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.nombre} ({self.moneda})"


class Categoria(models.Model):
    TIPOS = [
        ('ingreso', 'Ingreso'),
        ('gasto', 'Gasto'),
    ]

    nombre = models.CharField(max_length=50)
    tipo = models.CharField(max_length=10, choices=TIPOS)
    icono = models.CharField(max_length=50, blank=True)
    familia = models.ForeignKey(Familia, on_delete=models.CASCADE, related_name='categorias')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Movimiento(models.Model):
    TIPOS = [
        ('ingreso', 'Ingreso'),
        ('gasto', 'Gasto'),
    ]

    cuenta = models.ForeignKey(CuentaBancaria, on_delete=models.CASCADE, related_name='movimientos')
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True, related_name='movimientos')
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name='movimientos')
    familia = models.ForeignKey(Familia, on_delete=models.CASCADE, related_name='movimientos')
    fecha = models.DateTimeField(default=timezone.now)
    monto = models.DecimalField(max_digits=12, decimal_places=2)
    tipo = models.CharField(max_length=10, choices=TIPOS)
    descripcion = models.TextField(blank=True)
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-fecha', '-creado']

    def __str__(self):
        return f"{self.get_tipo_display()} - {self.monto} {self.cuenta.moneda}"
