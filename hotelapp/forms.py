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
        
class TipoHabitacionForm(forms.ModelForm):
    class Meta:
        model = mo.TipoHabitacion
        fields = ['nombre', 'descripcion', 'capacidad']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre del tipo de habitación...',
                    'type': 'text'
                }
            ),
            'descripcion': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Descripción...',
                    'type': 'text'
                }
            ),
            'capacidad': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'type': 'number',
                    'min': '1'
                }
            ),
        }
class HotelForm(forms.ModelForm):
    class Meta:
        model = mo.Hotel
        fields = ['nombre', 'web', 'correo', 'telefono', 'direccion']
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre del hotel...',
                    'type': 'text'
                }
            ),
            'web': forms.URLInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'https://www.ejemplo.cl'
                }
            ),
            'correo': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Correo de contacto...'
                }
            ),
            'telefono': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Teléfono de contacto...',
                    'type': 'text'
                }
            ),
            'direccion': forms.Select(attrs={'class': 'form-select'}),
        }


class HuespedForm(forms.ModelForm):
    class Meta:
        model = mo.Huesped
        fields = [
            'nombre',
            'apellido',
            'rut',
            'email',
            'telefono',
            'nacionalidad',
            'fecha_nacimiento',
            'direccion',
            'hotel',
        ]
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre...',
                    'type': 'text'
                }
            ),
            'apellido': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Apellido...',
                    'type': 'text'
                }
            ),
            'rut': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': '12.345.678-9',
                    'type': 'text'
                }
            ),
            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Correo electrónico...'
                }
            ),
            'telefono': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Teléfono...',
                    'type': 'text'
                }
            ),
            'nacionalidad': forms.Select(attrs={'class': 'form-select'}),
            'fecha_nacimiento': forms.DateInput(
                format='%Y-%m-%d',
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),
            'direccion': forms.Select(attrs={'class': 'form-select'}),
            'hotel': forms.Select(attrs={'class': 'form-select'}),
        }


class ReservaForm(forms.ModelForm):
    class Meta:
        model = mo.Reserva
        fields = ['habitacion', 'huesped', 'fecha_entrada', 'fecha_salida', 'estado']
        widgets = {
            'habitacion': forms.Select(attrs={'class': 'form-select'}),
            'huesped': forms.Select(attrs={'class': 'form-select'}),
            'fecha_entrada': forms.DateInput(
                format='%Y-%m-%d',
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),
            'fecha_salida': forms.DateInput(
                format='%Y-%m-%d',
                attrs={
                    'class': 'form-control',
                    'type': 'date'
                }
            ),
            'estado': forms.Select(attrs={'class': 'form-select'}),
        }

    def clean(self):
        datos = super().clean()
        entrada = datos.get('fecha_entrada')
        salida = datos.get('fecha_salida')
        if entrada and salida and salida <= entrada:
            self.add_error('fecha_salida', 'La fecha de salida debe ser posterior a la fecha de entrada.')
        return datos