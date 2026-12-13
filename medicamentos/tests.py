# Pruebas del modelo Medicamento
# - Detectar stock bajo.
# - Reconocer stock suficiente.
# - Rechazar un stock mínimo igual a cero.

# Pruebas del formulario MedicamentoForm
# - Validar que el nombre sea obligatorio.
# - Rechazar stock negativo.
# - Verificar el stock igual al mínimo.

# Pruebas de las vistas
# - Verificar el listado de medicamentos.
# - Verificar la creación de un medicamento.
# - Verificar la modificación de un medicamento.
# - Verificar la eliminación de un medicamento.

from django.test import TestCase
from django.core.exceptions import ValidationError
from django.urls import reverse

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

    def test_listar_medicamentos(self):
        respuesta = self.client.get(reverse("medicamentos:lista"))

        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, "medicamentos/lista.html")
        self.assertContains(respuesta, "Paracetamol")

    def test_crear_medicamento(self):
        datos = {
            "nombre": "Ibuprofeno",
            "laboratorio": "Bayer",
            "stock": 20,
            "stock_minimo": 5
        }

        respuesta = self.client.post(reverse("medicamentos:crear"), datos)

        self.assertRedirects(respuesta, reverse("medicamentos:lista"))
        self.assertTrue(Medicamento.objects.filter(nombre="Ibuprofeno").exists())

    def test_editar_medicamento(self):
        datos = {
            "nombre": "Paracetamol 500mg",
            "laboratorio": "Bagó",
            "stock": 15,
            "stock_minimo": 8
        }

        respuesta = self.client.post(
            reverse("medicamentos:editar", args=[self.medicamento.pk]),
            datos
        )

        self.assertRedirects(respuesta, reverse("medicamentos:lista"))

        self.medicamento.refresh_from_db()

        self.assertEqual(self.medicamento.nombre, "Paracetamol 500mg")
        self.assertEqual(self.medicamento.stock, 15)
        self.assertEqual(self.medicamento.stock_minimo, 8)

    def test_eliminar_medicamento(self):
        respuesta = self.client.post(
            reverse("medicamentos:eliminar", args=[self.medicamento.pk])
        )

        self.assertRedirects(respuesta, reverse("medicamentos:lista"))

        self.assertFalse(
            Medicamento.objects.filter(pk=self.medicamento.pk).exists()
        )

    def test_crear_medicamento_datos_invalidos(self):
        datos = {
            "nombre": "Ibuprofeno",
            "laboratorio": "Bayer",
            "stock": -5,
            "stock_minimo": 3
        }

        respuesta = self.client.post(reverse("medicamentos:crear"), datos)

        self.assertEqual(respuesta.status_code, 200)
        self.assertIn("stock", respuesta.context["form"].errors)
        self.assertFalse(
            Medicamento.objects.filter(nombre="Ibuprofeno").exists()
        )

    def test_stock_igual_al_minimo(self):
        self.medicamento.stock = 5
        self.medicamento.stock_minimo = 5

        self.assertFalse(self.medicamento.stock_bajo)

    def test_detalle_medicamento(self):
        respuesta = self.client.get(
            reverse("medicamentos:detalle", args=[self.medicamento.pk])
        )

        self.assertEqual(respuesta.status_code, 200)
        self.assertTemplateUsed(respuesta, "medicamentos/detalle.html")
        self.assertContains(respuesta, "Paracetamol")
        self.assertContains(respuesta, "Bagó")
        self.assertContains(respuesta, "Stock bajo")
        self.assertContains(respuesta, "Se recomienda realizar una reposición.")