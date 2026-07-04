from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Movimiento, Familia


class SignUpForm(UserCreationForm):
    nombre_familia = forms.CharField(max_length=100, label='Nombre de la familia')

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']


class MovimientoForm(forms.ModelForm):
    fecha = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        label='Fecha'
    )

    class Meta:
        model = Movimiento
        fields = ['cuenta', 'categoria', 'tipo', 'monto', 'fecha', 'descripcion']
        widgets = {
            'descripcion': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Ej. Compra supermercado, sueldo, factura...'}),
        }
