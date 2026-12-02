from django.shortcuts import render
from .models import Medicamento


def listar_medicamentos(request):
    medicamentos = Medicamento.objects.all().order_by("nombre")

    return render(
        request,
        "medicamentos/lista.html",
        {"medicamentos": medicamentos}
    )
