from django.shortcuts import render, redirect
from .models import Membresia
from .forms import MembresiaForm
# Create your views here.
def home(request):
    membresias = Membresia.objects.all()
    context = {'membresia': membresias}
    return render(request, 'membresias/home.html', context)

def agregar(request):
    if request.method == "POST":
        form = MembresiaForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('homeMembresias')
    else:
        form = MembresiaForm()
    context = {'form': form}
    return render(request, 'membresias/agregar.html', context)

def eliminar(request, membresia_id):
    membresia = Membresia.objects.get(id=membresia_id)
    membresia.delete()
    return redirect('homeMembresias')

def editar(request, membresia_id):
    membresia = Membresia.objects.get(id=membresia_id)
    if request.method == "POST":
        form = MembresiaForm(request.POST, request.FILES, instance=membresia)
        if form.is_valid():
            form.save()
            return redirect('homeMembresias')
    else:
        form = MembresiaForm(instance=membresia)
    context = {'form': form}
    return render(request, 'membresias/editar.html', context)

# Create your views here.
