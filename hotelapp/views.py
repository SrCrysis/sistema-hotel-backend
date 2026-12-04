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