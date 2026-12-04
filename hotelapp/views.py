from django.shortcuts import redirect, render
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

class CambiarEstadoBase(UpdateView):
    fields = ['habilitado']
    http_method_names = ['post']
    url_listado = None

    def form_valid(self, form):
        self.object = form.save()
        return redirect(self.url_listado)


class CambiarEstadoHabitacion(CambiarEstadoBase):
    model = mo.Habitacion
    url_listado = 'listado_habitaciones'


class CambiarEstadoTipo(CambiarEstadoBase):
    model = mo.TipoHabitacion
    url_listado = 'listado_tipos'


class CambiarEstadoHotel(CambiarEstadoBase):
    model = mo.Hotel
    url_listado = 'listado_hoteles'


class CambiarEstadoHuesped(CambiarEstadoBase):
    model = mo.Huesped
    url_listado = 'listado_huespedes'


class CambiarEstadoReserva(CambiarEstadoBase):
    model = mo.Reserva
    url_listado = 'listado_reservas'


class DetalleTipo(DetailView):
    model = mo.TipoHabitacion
    template_name = 'hotelapp/tipo_habitacion/detalle_tipo.html'


class EliminarTipo(DeleteView):
    model = mo.TipoHabitacion
    success_url = reverse_lazy('listado_tipos')
    template_name = 'confirmar_eliminar.html'
    extra_context = {
        'titulo': 'Eliminar Tipo de Habitación',
        'url_volver': reverse_lazy('listado_tipos'),
    }


class DetalleHotel(DetailView):
    model = mo.Hotel
    template_name = 'hotelapp/hotel/detalle_hotel.html'


class EliminarHotel(DeleteView):
    model = mo.Hotel
    success_url = reverse_lazy('listado_hoteles')
    template_name = 'confirmar_eliminar.html'
    extra_context = {
        'titulo': 'Eliminar Hotel',
        'url_volver': reverse_lazy('listado_hoteles'),
    }


class DetalleHuesped(DetailView):
    model = mo.Huesped
    template_name = 'hotelapp/huesped/detalle_huesped.html'


class EliminarHuesped(DeleteView):
    model = mo.Huesped
    success_url = reverse_lazy('listado_huespedes')
    template_name = 'confirmar_eliminar.html'
    extra_context = {
        'titulo': 'Eliminar Huésped',
        'url_volver': reverse_lazy('listado_huespedes'),
    }


class ListadoEstados(ListView):
    model = mo.EstadoHabitacion
    template_name = 'hotelapp/estado_habitacion/lista_estados.html'


class CrearEstado(CreateView):
    form_class = fo.EstadoHabitacionForm
    model = mo.EstadoHabitacion
    success_url = reverse_lazy('listado_estados')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Agregar Estado de Habitación',
        'url_volver': reverse_lazy('listado_estados'),
    }


class ActualizarEstado(UpdateView):
    form_class = fo.EstadoHabitacionForm
    model = mo.EstadoHabitacion
    success_url = reverse_lazy('listado_estados')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Editar Estado de Habitación',
        'url_volver': reverse_lazy('listado_estados'),
    }


class DetalleEstado(DetailView):
    model = mo.EstadoHabitacion
    template_name = 'hotelapp/estado_habitacion/detalle_estado.html'


class EliminarEstado(DeleteView):
    model = mo.EstadoHabitacion
    success_url = reverse_lazy('listado_estados')
    template_name = 'confirmar_eliminar.html'
    extra_context = {
        'titulo': 'Eliminar Estado de Habitación',
        'url_volver': reverse_lazy('listado_estados'),
    }


class CambiarEstadoEstado(CambiarEstadoBase):
    model = mo.EstadoHabitacion
    url_listado = 'listado_estados'


class ListadoUbicaciones(ListView):
    model = mo.UbicacionHabitacion
    template_name = 'hotelapp/ubicacion_habitacion/lista_ubicaciones.html'


class CrearUbicacion(CreateView):
    form_class = fo.UbicacionHabitacionForm
    model = mo.UbicacionHabitacion
    success_url = reverse_lazy('listado_ubicaciones')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Agregar Ubicación de Habitación',
        'url_volver': reverse_lazy('listado_ubicaciones'),
    }


class ActualizarUbicacion(UpdateView):
    form_class = fo.UbicacionHabitacionForm
    model = mo.UbicacionHabitacion
    success_url = reverse_lazy('listado_ubicaciones')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Editar Ubicación de Habitación',
        'url_volver': reverse_lazy('listado_ubicaciones'),
    }


class DetalleUbicacion(DetailView):
    model = mo.UbicacionHabitacion
    template_name = 'hotelapp/ubicacion_habitacion/detalle_ubicacion.html'


class EliminarUbicacion(DeleteView):
    model = mo.UbicacionHabitacion
    success_url = reverse_lazy('listado_ubicaciones')
    template_name = 'confirmar_eliminar.html'
    extra_context = {
        'titulo': 'Eliminar Ubicación de Habitación',
        'url_volver': reverse_lazy('listado_ubicaciones'),
    }


class CambiarEstadoUbicacion(CambiarEstadoBase):
    model = mo.UbicacionHabitacion
    url_listado = 'listado_ubicaciones'


class ListadoDirecciones(ListView):
    model = mo.Direccion
    template_name = 'hotelapp/direccion/lista_direcciones.html'


class CrearDireccion(CreateView):
    form_class = fo.DireccionForm
    model = mo.Direccion
    success_url = reverse_lazy('listado_direcciones')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Agregar Dirección',
        'url_volver': reverse_lazy('listado_direcciones'),
    }


class ActualizarDireccion(UpdateView):
    form_class = fo.DireccionForm
    model = mo.Direccion
    success_url = reverse_lazy('listado_direcciones')
    template_name = 'formulario.html'
    extra_context = {
        'titulo': 'Editar Dirección',
        'url_volver': reverse_lazy('listado_direcciones'),
    }


class DetalleDireccion(DetailView):
    model = mo.Direccion
    template_name = 'hotelapp/direccion/detalle_direccion.html'


class EliminarDireccion(DeleteView):
    model = mo.Direccion
    success_url = reverse_lazy('listado_direcciones')
    template_name = 'confirmar_eliminar.html'
    extra_context = {
        'titulo': 'Eliminar Dirección',
        'url_volver': reverse_lazy('listado_direcciones'),
    }


class CambiarEstadoDireccion(CambiarEstadoBase):
    model = mo.Direccion
    url_listado = 'listado_direcciones'