from django import forms
from .models import Producto

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['producto', 'imagen', 'descripcion', 'stock', 'estado', 'precio_venta']