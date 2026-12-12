from django.core.exceptions import ValidationError
from django.test import TestCase

from medicamentos.models import Medicamento

from .models import MovimientoStock
from .servicios import registrar_salida


class SalidaStockTests(TestCase):
    def setUp(self):
        self.medicamento = Medicamento.objects.create(
            nombre="Ibuprofeno 400",
            laboratorio="Laboratorio Demo",
            stock=4,
            stock_minimo=5,
        )

    def test_salida_mayor_al_stock_se_rechaza(self):
        with self.assertRaises(ValidationError):
            registrar_salida(self.medicamento, 5)

        self.medicamento.refresh_from_db()
        self.assertEqual(self.medicamento.stock, 4)
        self.assertEqual(MovimientoStock.objects.count(), 0)
