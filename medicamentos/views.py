from django.shortcuts import render, redirect, get_object_or_404
from .models import Medicamento
from .forms import MedicamentoForm


def listar_medicamentos(request):
    medicamentos = Medicamento.objects.all().order_by("nombre")

    return render(
        request,
        "medicamentos/lista.html",
        {"medicamentos": medicamentos}
    )


def detalle_medicamento(request, pk):
    medicamento = get_object_or_404(Medicamento, pk=pk)

    return render(
        request,
        "medicamentos/detalle.html",
        {"medicamento": medicamento}
    )


def crear_medicamento(request):
    if request.method == "POST":
        form = MedicamentoForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("medicamentos:lista")
    else:
        form = MedicamentoForm()

    return render(
        request,
        "medicamentos/formulario.html",
        {"form": form}
    )


def editar_medicamento(request, pk):
    medicamento = get_object_or_404(Medicamento, pk=pk)

    if request.method == "POST":
        form = MedicamentoForm(request.POST, instance=medicamento)

        if form.is_valid():
            form.save()
            return redirect("medicamentos:lista")
    else:
        form = MedicamentoForm(instance=medicamento)

    return render(
        request,
        "medicamentos/formulario.html",
        {"form": form}
    )


def eliminar_medicamento(request, pk):
    medicamento = get_object_or_404(Medicamento, pk=pk)

    if request.method == "POST":
        medicamento.delete()
        return redirect("medicamentos:lista")

    return render(
        request,
        "medicamentos/confirmar_eliminar.html",
        {"medicamento": medicamento}
    )