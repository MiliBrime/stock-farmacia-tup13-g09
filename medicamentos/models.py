from django.db import models

class Medicamento(models.Model):
    nombre = models.CharField(max_length=120)
    laboratorio = models.CharField(max_length=120)
    stock = models.PositiveBigIntegerField(default=0)
    stock_minimo = models.PositiveBigIntegerField()

    def __str__(self):
        return f"{self.nombre} - {self.laboratorio}"

    @property
    def stock_bajo(self):
        return self.stock < self.stock_minimo
    