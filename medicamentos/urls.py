from django.urls import path
from . import views

urlpatterns = [
    path("", views.listar_medicamentos, name="lista_medicamentos"),
    path("nuevo/", views.crear_medicamento, name="crear_medicamento")
]
