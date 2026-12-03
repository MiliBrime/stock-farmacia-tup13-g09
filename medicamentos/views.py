from django.shortcuts import render, redirect
from .models import Medicamento
from .forms import MedicamentoForm


def listar_medicamentos(request):
    medicamentos = Medicamento.objects.all().order_by("nombre")

    return render(
        request,
        "medicamentos/lista.html",
        {"medicamentos": medicamentos}
    )
def crear_medicamento(request):
    if request.method == "POST":
        form = MedicamentoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("lista_medicamentos")
    else:
        form = MedicamentoForm()

    return render(
        request,
        "medicamentos/formulario.html",
        {"form": form}
    )
