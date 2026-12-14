
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from django.db.models.deletion import ProtectedError

from .models import Medicamento
from .forms import MedicamentoForm
from proveedores.models import Proveedor


def listar_medicamentos(request):
    medicamentos = Medicamento.objects.prefetch_related(
        "proveedores"
    ).order_by("nombre")

    proveedores = Proveedor.objects.filter(
        activo=True
    ).order_by("razon_social")

    proveedor_id = request.GET.get("proveedor")

    if proveedor_id and proveedor_id.isdecimal():
        medicamentos = medicamentos.filter(
            proveedores__id=proveedor_id
        )

    # Calcular el stock total de todos los medicamentos
    total_stock = Medicamento.objects.aggregate(
        total=Sum("stock")
    )["total"] or 0

    return render(
        request,
        "medicamentos/lista.html",
        {
            "medicamentos": medicamentos,
            "proveedores": proveedores,
            "proveedor_id": proveedor_id,
            "total_stock": total_stock,
        }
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
            messages.success(
                request,
                "Medicamento registrado correctamente."
            )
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
        form = MedicamentoForm(
            request.POST,
            instance=medicamento
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Medicamento actualizado correctamente."
            )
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
        try:
            medicamento.delete()
            messages.success(
                request,
                "Medicamento eliminado correctamente."
            )

        except ProtectedError:
            messages.error(
                request,
                "No se puede eliminar el medicamento porque "
                "tiene movimientos de stock asociados."
            )

        return redirect("medicamentos:lista")

    return render(
        request,
        "medicamentos/confirmar_eliminar.html",
        {"medicamento": medicamento}
    )
