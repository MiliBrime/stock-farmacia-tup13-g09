from django import forms

from proveedores.models import Proveedor

from .models import MovimientoStock


class MovimientoForm(forms.ModelForm):
    class Meta:
        model = MovimientoStock
        fields = ["tipo", "medicamento", "proveedor", "cantidad"]
        help_texts = {
            "proveedor": "Obligatorio en las entradas. En las salidas dejalo vacío.",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["proveedor"].queryset = Proveedor.objects.filter(activo=True)
        for campo in self.fields.values():
            if isinstance(campo.widget, forms.Select):
                campo.widget.attrs["class"] = "form-select"
            else:
                campo.widget.attrs["class"] = "form-control"

    def clean(self):
        datos = super().clean()
        if datos.get("tipo") == MovimientoStock.Tipo.SALIDA and datos.get("proveedor"):
            self.add_error("proveedor", "Las salidas no registran proveedor.")
        return datos