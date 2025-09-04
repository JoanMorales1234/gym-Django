from .models import Ventas 
from django import forms 

class FormVentas(forms.ModelForm): 
    class Meta: 
        model= Ventas  
        fields=['id_venta', 'id_usuario', 'prec_total', 'metodo_pago']