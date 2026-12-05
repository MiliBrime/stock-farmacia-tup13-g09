from django import forms
from .models import Medicamento

class MedicamentoForm(forms.ModelForm):
    class Meta:
        model = Medicamento
        fields = [
            "nombre",
            "laboratorio",
            "stock",
            "stock_minimo",
        ]
        widgets = {
            "nombre": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "laboratorio": forms.TextInput(
                attrs={"class": "form-control"}
            ),
            "stock": forms.NumberInput(
                attrs={"class": "form-control"}
            ),
            "stock_minimo": forms.NumberInput(
                attrs={"class": "form-control"}
            ),
        }

        error_messages = {
            "stock_minimo": {
                "min_value": "El stock mínimo debe ser mayor a cero."
            }
        }
