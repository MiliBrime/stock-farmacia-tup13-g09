
from django.core.management.base import BaseCommand
from django.db import transaction
from django.db.models import Sum

from proveedores.models import Proveedor
from medicamentos.models import Medicamento
from movimientos.servicios import registrar_entrada, registrar_salida


def generar_cuit(base):
    """Genera un CUIT ficticio con dígito verificador válido."""

    multiplicadores = [5, 4, 3, 2, 7, 6, 5, 4, 3, 2]

    suma = sum(
        int(digito) * multiplicador
        for digito, multiplicador in zip(base, multiplicadores)
    )

    verificador = 11 - (suma % 11)

    if verificador == 11:
        verificador = 0
    elif verificador == 10:
        verificador = 9

    return base + str(verificador)


class Command(BaseCommand):

    help = "Carga proveedores, medicamentos y movimientos ficticios."

    @transaction.atomic
    def handle(self, *args, **options):

        nombre_referencia = "Demo Droguería Central S.R.L."

        # Evitar cargar los mismos datos dos veces
        if Proveedor.objects.filter(
            razon_social=nombre_referencia
        ).exists():
            self.stdout.write(
                self.style.WARNING(
                    "Los datos de demostración ya están cargados."
                )
            )
            return

        self.stdout.write("Iniciando carga de datos de demostración...")

        # -------------------------------------------------
        # 1. CREAR PROVEEDORES
        # -------------------------------------------------

        datos_proveedores = [
            (
                "Demo Droguería Central S.R.L.",
                "Droguería Central",
                "3070000001",
            ),
            (
                "Demo Laboratorios del Sur S.A.",
                "Laboratorios del Sur",
                "3070000002",
            ),
            (
                "Demo Distribuidora Médica S.R.L.",
                "Distribuidora Médica",
                "3070000003",
            ),
            (
                "Demo Farmacéutica Nacional S.A.",
                "Farmacéutica Nacional",
                "3070000004",
            ),
        ]

        proveedores = []

        for razon_social, fantasia, base_cuit in datos_proveedores:

            proveedor = Proveedor(
                razon_social=razon_social,
                nombre_fantasia=fantasia,
                cuit=generar_cuit(base_cuit),
                telefono="2215550000",
                email="demo@farmavia.com",
                direccion="La Plata, Buenos Aires",
                activo=True,
            )

            proveedor.full_clean()
            proveedor.save()

            proveedores.append(proveedor)

        self.stdout.write("4 proveedores creados.")

        # -------------------------------------------------
        # 2. CREAR MEDICAMENTOS Y ASOCIAR PROVEEDORES
        # -------------------------------------------------

        datos_medicamentos = [
            ("Paracetamol 500 mg", "Bayer", 20, [0, 1], 100, 20),
            ("Ibuprofeno 400 mg", "Pfizer", 15, [0, 2], 80, 10),
            ("Amoxicilina 500 mg", "Roemmers", 20, [1, 3], 60, 15),
            ("Loratadina 10 mg", "Bago", 10, [2], 50, 45),
            ("Omeprazol 20 mg", "Gador", 15, [0, 3], 70, 10),
            ("Diclofenac 50 mg", "Novartis", 10, [1, 2], 40, 5),
            ("Enalapril 10 mg", "Roemmers", 15, [3], 90, 20),
            ("Metformina 850 mg", "Bago", 20, [0, 2, 3], 75, 15),
        ]

        medicamentos = []

        for nombre, laboratorio, minimo, indices, entrada, salida in datos_medicamentos:

            medicamento = Medicamento.objects.create(
                nombre=nombre,
                laboratorio=laboratorio,
                stock=0,
                stock_minimo=minimo,
            )

            # Asociar proveedores
            for indice in indices:
                medicamento.proveedores.add(proveedores[indice])

            medicamentos.append(
                (medicamento, entrada, salida, indices[0])
            )

        self.stdout.write("8 medicamentos creados y asociados.")

        # -------------------------------------------------
        # 3. REGISTRAR MOVIMIENTOS DE STOCK
        # -------------------------------------------------

        for medicamento, entrada, salida, indice_proveedor in medicamentos:

            # Registrar entrada mediante el servicio del proyecto
            registrar_entrada(
                medicamento,
                entrada,
                proveedores[indice_proveedor],
            )

            # Registrar salida mediante el servicio del proyecto
            registrar_salida(
                medicamento,
                salida,
            )

        self.stdout.write("16 movimientos de stock registrados.")

        # -------------------------------------------------
        # 4. RESUMEN
        # -------------------------------------------------

        total_stock = Medicamento.objects.aggregate(
            total=Sum("stock")
        )["total"] or 0

        self.stdout.write("")
        self.stdout.write(
            self.style.SUCCESS(
                "¡Datos de demostración cargados correctamente!"
            )
        )

        self.stdout.write("Proveedores: 4")
        self.stdout.write("Medicamentos: 8")
        self.stdout.write("Movimientos: 16")
        self.stdout.write(f"Unidades disponibles: {total_stock}")
