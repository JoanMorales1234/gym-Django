from django.db import models

class Ventas(models.Model): 
    id_venta=models.IntegerField(default=0)
    id_usuario= models.IntegerField(default=0)
    fecha_venta= models.DateTimeField(auto_now=True) 
    prec_total= models.IntegerField(default=0)
    
    Metodo_Choice=[ 
        ('Fisico','Fisico'),
        ('Debito','Debito'),  
        ('Credito','Credito'),
        ('PSE','PSE'), 
    ]
    metodo_pago= models.CharField ( 
        
        choices= Metodo_Choice, 
        default= 'Fisico', 
        max_length=7,
    )

    

    def __str__(self): 
        return f"id_venta{self.id_venta} - id_usuario{self.id_usuario} - Fecha{self.fecha_venta} - Precio{self.prec_total} - Metodo de pago{self.metodo_pago}"

# Create your models here.
  

    

    
    