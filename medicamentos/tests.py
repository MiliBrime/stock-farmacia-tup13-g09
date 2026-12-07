# detecte stock bajo, 
# reconozca stock suficiente,
# rechace un mínimo igual a cero, 
# exija nombre,
# no acepte stock negativo.


from django.test import TestCase
from django.core.exceptions import ValidationError

from .models import Medicamento
from .forms import MedicamentoForm


class MedicamentoTests(TestCase):

    def setUp(self):
        self.medicamento = Medicamento.objects.create(
            nombre="Paracetamol",
            laboratorio="Bagó",
            stock=4,
            stock_minimo=5
        )

    def test_stock_bajo(self):
        self.assertTrue(self.medicamento.stock_bajo)

    def test_stock_suficiente(self):
        self.medicamento.stock = 10
        self.assertFalse(self.medicamento.stock_bajo)

    def test_stock_minimo_cero(self):
        self.medicamento.stock_minimo = 0

        with self.assertRaises(ValidationError):
            self.medicamento.full_clean()

    def test_formulario_sin_nombre(self):
        datos = {
            "nombre": "",
            "laboratorio": "Bagó",
            "stock": 10,
            "stock_minimo": 5
        }

        formulario = MedicamentoForm(data=datos)
        self.assertFalse(formulario.is_valid())

    def test_formulario_stock_negativo(self):
        datos = {
            "nombre": "Ibuprofeno",
            "laboratorio": "Bayer",
            "stock": -3,
            "stock_minimo": 5
        }

        formulario = MedicamentoForm(data=datos)
        self.assertFalse(formulario.is_valid())
