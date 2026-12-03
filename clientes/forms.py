from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Cliente


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ('nombre', 'apellidos', 'fecha_nac')
        widgets = {
            'fecha_nac': forms.TextInput(attrs={'placeholder': 'AAAA-MM-DD'}),
        }


class RegistroForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]


class BusquedaClienteForm(forms.Form):
    busqueda = forms.CharField(
        required=False,
        label='Buscar cliente',
        widget=forms.TextInput(attrs={
            'placeholder': 'Nombre o apellido...',
            'class': 'input-busqueda'
        })
    )