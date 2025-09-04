from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", views.homeProductos, name="homeProductos"),
    path("agregar/",views.agregar, name="agregarProductos"),
    path("eliminar/<int:producto_id>/",views.eliminar, name="eliminarProductos"),
    path("editar/<int:producto_id>/",views.editar, name="editarProductos"),
]