from django.db import models

# Create your models here.
class Producto(models.Model):
    producto = models.CharField(max_length=100)
    imagen = models.ImageField(upload_to='productos/', blank=True, null=True)
    descripcion = models.TextField(blank=True)
    stock = models.PositiveIntegerField(default=0)
    estado = models.CharField(max_length=20, choices=[('disponible', 'Disponible'), ('agotado', 'Agotado')], default='disponible')    
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    def __str__(self):
        return self.producto


# Create your models here.
