from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="homeMembresias"),
    path("agregar/",views.agregar,name="agregarMembresias"),
    path("eliminar/<int:membresia_id>/", views.eliminar, name="eliminarMembresias"),
    path("editar/<int:membresia_id>/", views.editar, name="editarMembresias"),
]