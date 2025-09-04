from django.contrib import admin
from django.urls import path,include 
from . import views

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('', views.home, name='homeVentas'), 
    path('agregar/', views.agregar, name='agregarVentas'), 
    path('eliminar/<int:vents_id>/', views.eliminar, name='eliminarVentas'), 
    path('editar/<int:vents_id>/', views.editar, name="editarVentas")
]