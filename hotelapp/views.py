from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DetailView, DeleteView
from rest_framework import viewsets

from . import forms as fo
from . import models as mo
from . import serializers as ser


def bienvenida(request):
    return render(request, 'hotelapp/bienvenida.html')

def inicio(request):
    return render(request, 'inicio.html')


class PaisViewSet(viewsets.ModelViewSet):
    queryset = mo.Pais.objects.all()
    serializer_class = ser.PaisSerializer


class RegionViewSet(viewsets.ModelViewSet):
    queryset = mo.Region.objects.all()
    serializer_class = ser.RegionSerializer


class ProvinciaViewSet(viewsets.ModelViewSet):
    queryset = mo.Provincia.objects.all()
    serializer_class = ser.ProvinciaSerializer


class ComunaViewSet(viewsets.ModelViewSet):
    queryset = mo.Comuna.objects.all()
    serializer_class = ser.ComunaSerializer


class DireccionViewSet(viewsets.ModelViewSet):
    queryset = mo.Direccion.objects.all()
    serializer_class = ser.DireccionSerializer


class HotelViewSet(viewsets.ModelViewSet):
    queryset = mo.Hotel.objects.all()
    serializer_class = ser.HotelSerializer


class TipoHabitacionViewSet(viewsets.ModelViewSet):
    queryset = mo.TipoHabitacion.objects.all()
    serializer_class = ser.TipoHabitacionSerializer


class EstadoHabitacionViewSet(viewsets.ModelViewSet):
    queryset = mo.EstadoHabitacion.objects.all()
    serializer_class = ser.EstadoHabitacionSerializer


class UbicacionHabitacionViewSet(viewsets.ModelViewSet):
    queryset = mo.UbicacionHabitacion.objects.all()
    serializer_class = ser.UbicacionHabitacionSerializer


class HuespedViewSet(viewsets.ModelViewSet):
    queryset = mo.Huesped.objects.all()
    serializer_class = ser.HuespedSerializer


class HabitacionViewSet(viewsets.ModelViewSet):
    queryset = mo.Habitacion.objects.all()
    serializer_class = ser.HabitacionSerializer


class ReservaViewSet(viewsets.ModelViewSet):
    queryset = mo.Reserva.objects.all()
    serializer_class = ser.ReservaSerializer

# ---------------------------------------------------------------------------
# CRUD web de Habitaciones (vistas de clase)
# ---------------------------------------------------------------------------

class ListadoHabitaciones(ListView):
    model = mo.Habitacion
    template_name = 'hotelapp/habitacion/lista_habitaciones.html'


class CrearHabitacion(CreateView):
    form_class = fo.HabitacionForm
    model = mo.Habitacion
    success_url = reverse_lazy('listado_habitaciones')
    template_name = 'hotelapp/habitacion/formulario_habitacion.html'


class ActualizarHabitacion(UpdateView):
    form_class = fo.HabitacionForm
    model = mo.Habitacion
    success_url = reverse_lazy('listado_habitaciones')
    template_name = 'hotelapp/habitacion/formulario_habitacion.html'


class DetalleHabitacion(DetailView):
    model = mo.Habitacion
    template_name = 'hotelapp/habitacion/detalle_habitacion.html'


class EliminarHabitacion(DeleteView):
    model = mo.Habitacion
    success_url = reverse_lazy('listado_habitaciones')
    template_name = 'hotelapp/habitacion/eliminar_habitacion.html'

# ---------------------------------------------------------------------------
# CRUD web de Tipos de habitación
# ---------------------------------------------------------------------------

class ListadoTipos(ListView):
    model = mo.TipoHabitacion
    template_name = 'hotelapp/tipo_habitacion/lista_tipos.html'


class CrearTipo(CreateView):
    form_class = fo.TipoHabitacionForm
    model = mo.TipoHabitacion
    success_url = reverse_lazy('listado_tipos')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Agregar Tipo de Habitación',
        'url_volver': reverse_lazy('listado_tipos'),
    }


class ActualizarTipo(UpdateView):
    form_class = fo.TipoHabitacionForm
    model = mo.TipoHabitacion
    success_url = reverse_lazy('listado_tipos')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Editar Tipo de Habitación',
        'url_volver': reverse_lazy('listado_tipos'),
    }

    # ---------------------------------------------------------------------------
# CRUD web de Hoteles
# ---------------------------------------------------------------------------

class ListadoHoteles(ListView):
    model = mo.Hotel
    template_name = 'hotelapp/hotel/lista_hoteles.html'


class CrearHotel(CreateView):
    form_class = fo.HotelForm
    model = mo.Hotel
    success_url = reverse_lazy('listado_hoteles')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Agregar Hotel',
        'url_volver': reverse_lazy('listado_hoteles'),
    }


class ActualizarHotel(UpdateView):
    form_class = fo.HotelForm
    model = mo.Hotel
    success_url = reverse_lazy('listado_hoteles')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Editar Hotel',
        'url_volver': reverse_lazy('listado_hoteles'),
    }


# ---------------------------------------------------------------------------
# CRUD web de Huéspedes
# ---------------------------------------------------------------------------

class ListadoHuespedes(ListView):
    model = mo.Huesped
    template_name = 'hotelapp/huesped/lista_huespedes.html'


class CrearHuesped(CreateView):
    form_class = fo.HuespedForm
    model = mo.Huesped
    success_url = reverse_lazy('listado_huespedes')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Agregar Huésped',
        'url_volver': reverse_lazy('listado_huespedes'),
    }


class ActualizarHuesped(UpdateView):
    form_class = fo.HuespedForm
    model = mo.Huesped
    success_url = reverse_lazy('listado_huespedes')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Editar Huésped',
        'url_volver': reverse_lazy('listado_huespedes'),
    }


# ---------------------------------------------------------------------------
# CRUD web de Reservas
# ---------------------------------------------------------------------------

class ListadoReservas(ListView):
    model = mo.Reserva
    template_name = 'hotelapp/reserva/lista_reservas.html'


class CrearReserva(CreateView):
    form_class = fo.ReservaForm
    model = mo.Reserva
    success_url = reverse_lazy('listado_reservas')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Agregar Reserva',
        'url_volver': reverse_lazy('listado_reservas'),
    }


class ActualizarReserva(UpdateView):
    form_class = fo.ReservaForm
    model = mo.Reserva
    success_url = reverse_lazy('listado_reservas')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Editar Reserva',
        'url_volver': reverse_lazy('listado_reservas'),
    }


class DetalleReserva(DetailView):
    model = mo.Reserva
    template_name = 'hotelapp/reserva/detalle_reserva.html'


class EliminarReserva(DeleteView):
    model = mo.Reserva
    success_url = reverse_lazy('listado_reservas')
    template_name = 'confirmar_eliminar.html'
    extra_context = {
        'titulo': 'Eliminar Reserva',
        'url_volver': reverse_lazy('listado_reservas'),
    }