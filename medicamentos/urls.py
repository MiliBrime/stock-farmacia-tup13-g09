from django.urls import path
from . import views

urlpatterns = [
    path("", views.listar_medicamentos, name="lista_medicamentos"),
    path("nuevo/", views.crear_medicamento, name="crear_medicamento"),
    path("detalle/<int:pk>/", views.detalle_medicamento, name="detalle_medicamento"),
    path("editar/<int:pk>/", views.editar_medicamento, name="editar_medicamento"),
    path("eliminar/<int:pk>/", views.eliminar_medicamento, name="eliminar_medicamento"),
]
