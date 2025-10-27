from django import forms
from .models import Proveedor, Producto

class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = '__all__'
        # Podrías excluir id_provedor si quieres dejar que Django lo maneje
        # exclude = ['id_provedor'] 

# app_farmacia/forms.py (Solo la clase ProductoForm)

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        # Aseguramos que el nuevo campo se incluya:
        fields = '__all__'