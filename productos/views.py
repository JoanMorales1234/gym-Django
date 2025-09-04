from django.shortcuts import render, redirect
from .models import Producto
from .forms import ProductoForm

# Create your views here.
def homeProductos(request):
    productos = Producto.objects.all()
    context = {'productos':productos}
    return render(request, 'productos/homeProductos.html', context)

def agregar(request):
    if request.method =="POST":
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('homeProductos')
    else:
        form = ProductoForm()
    context = {'form': form}
    return render(request, 'productos/agregar.html', context)

def eliminar(request, producto_id):
    producto = Producto.objects.get(id=producto_id)
    producto.delete()
    return redirect("homeProductos")

def editar(request, producto_id):
    producto = Producto.objects.get(id=producto_id)
    if request.method =="POST":
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect("homeProductos")
    else:
        form = ProductoForm(instance=producto)
    context = {"form":form}
    return render(request, "productos/editar.html", context)


# Create your views here.
