
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Proveedor
from .forms import ProveedorForm


def lista_proveedores(request):
    proveedores = Proveedor.objects.all().order_by("razon_social")

    return render(
        request,
        "proveedores/lista.html",
        {"proveedores": proveedores}
    )


def crear_proveedor(request):
    if request.method == "POST":
        form = ProveedorForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "Proveedor registrado correctamente.")
            return redirect("proveedores:lista")
    else:
        form = ProveedorForm()

    return render(
        request,
        "proveedores/formulario.html",
        {"form": form, "titulo": "Registrar proveedor"}
    )


def detalle_proveedor(request, pk):
    proveedor = get_object_or_404(Proveedor, pk=pk)

    return render(
        request,
        "proveedores/detalle.html",
        {"proveedor": proveedor}
    )


def editar_proveedor(request, pk):
    proveedor = get_object_or_404(Proveedor, pk=pk)

    if request.method == "POST":
        form = ProveedorForm(request.POST, instance=proveedor)

        if form.is_valid():
            form.save()
            messages.success(request, "Proveedor actualizado correctamente.")
            return redirect("proveedores:lista")
    else:
        form = ProveedorForm(instance=proveedor)

    return render(
        request,
        "proveedores/formulario.html",
        {"form": form, "titulo": "Editar proveedor"}
    )


def dar_de_baja_proveedor(request, pk):
    proveedor = get_object_or_404(Proveedor, pk=pk)

    if request.method == "POST":
        proveedor.activo = False
        proveedor.save()
        messages.success(request, "Proveedor dado de baja correctamente.")
        return redirect("proveedores:lista")

    return render(
        request,
        "proveedores/confirmar_baja.html",
        {"proveedor": proveedor}
    )
