from django.test import TestCase
from django.urls import reverse


class InicioInterfazTests(TestCase):

    def test_carga_pagina_inicio(self):
        respuesta = self.client.get(reverse('inicio'))
        self.assertEqual(respuesta.status_code, 200)

    def test_herencia_plantilla_base(self):
        respuesta = self.client.get(reverse('inicio'))
        self.assertTemplateUsed(respuesta, 'base.html')
        self.assertTemplateUsed(respuesta, 'inicio.html')
        self.assertContains(respuesta, 'Stock Farmacia')

    def test_contexto_panel_inicio_tiene_totales(self):
        respuesta = self.client.get(reverse('inicio'))
        self.assertIn('total_medicamentos', respuesta.context)
        self.assertIn('total_proveedores', respuesta.context)
        self.assertIn('cantidad_stock_bajo', respuesta.context)

    def test_conteo_medicamentos_y_bajo_minimo(self):
        try:
            from medicamentos.models import Medicamento  # type: ignore
        except ImportError:
            self.skipTest('La app medicamentos todavía no está integrada en esta rama.')

        Medicamento.objects.create(
            nombre='Paracetamol', laboratorio='Bagó', stock=3, stock_minimo=5
        )
        Medicamento.objects.create(
            nombre='Ibuprofeno', laboratorio='Bayer', stock=5, stock_minimo=5
        )
        Medicamento.objects.create(
            nombre='Amoxicilina', laboratorio='Roemmers', stock=12, stock_minimo=5
        )

        respuesta = self.client.get(reverse('inicio'))
        self.assertEqual(respuesta.context['total_medicamentos'], 3)
        self.assertEqual(respuesta.context['cantidad_stock_bajo'], 1)