from django import forms

from . import models as mo


class HabitacionForm(forms.ModelForm):
    class Meta:
        model = mo.Habitacion
        fields = [
            'numero',
            'tipo',
            'estado',
            'ubicacion',
            'hotel',
            'precio_noche',
            'disponible',
        ]
        widgets = {
            'numero': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Número de habitación...',
                    'type': 'text'
                }
            ),
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'ubicacion': forms.Select(attrs={'class': 'form-select'}),
            'hotel': forms.Select(attrs={'class': 'form-select'}),
            'precio_noche': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Precio por noche...',
                    'type': 'number',
                    'step': '0.01'
                }
            ),
            'disponible': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }