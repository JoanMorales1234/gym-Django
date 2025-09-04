from django.shortcuts import render, redirect
from .models import Ventas 
from .forms import FormVentas

def home(request): 

    Contend_ventas= Ventas.objects.all() 
    ContendHome={'Contend':Contend_ventas}
    return render(request, "ventas/home.html", ContendHome) 

def agregar (request): 

    if request.method == "POST": 

        new= FormVentas (request.POST) 
        if new.is_valid():  
            new.save() 
            return redirect('homeVentas')
    else: 
        new= FormVentas() 
    Contend={'new':new} 
    return render (request, 'ventas/agregar.html', Contend) 

def eliminar (request, vents_id):
    
    delventa= Ventas.objects.get(id=vents_id) 
    delventa.delete() 
    return redirect("homeVentas")

def editar (request, vents_id): 

    editventa= Ventas.objects.get(id=vents_id) 

    if request.method == "POST": 
        
        edit= FormVentas(request.POST, instance=editventa) 
        if edit.is_valid(): 
            edit.save() 
            return redirect("homeVentas") 
    else: 
        edit=FormVentas(instance=editventa) 
    Contend={"new":edit} 
    return render (request, "ventas/editar.html", Contend)

# Create your views here.
