from django.urls import path, include
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r'paises', views.PaisViewSet)
router.register(r'regiones', views.RegionViewSet)
router.register(r'provincias', views.ProvinciaViewSet)
router.register(r'comunas', views.ComunaViewSet)
router.register(r'direcciones', views.DireccionViewSet)
router.register(r'hoteles', views.HotelViewSet)
router.register(r'tipos-habitacion', views.TipoHabitacionViewSet)
router.register(r'estados-habitacion', views.EstadoHabitacionViewSet)
router.register(r'ubicaciones-habitacion', views.UbicacionHabitacionViewSet)
router.register(r'huespedes', views.HuespedViewSet)
router.register(r'habitaciones', views.HabitacionViewSet)
router.register(r'reservas', views.ReservaViewSet)

urlpatterns = [
    path('', views.bienvenida, name='bienvenida'),
    path('inicio/', views.inicio, name='inicio'),
    path('tipos-habitacion/', views.ListadoTipos.as_view(), name='listado_tipos'),
    path('tipos-habitacion/crear/', views.CrearTipo.as_view(), name='crear_tipo'),
    path('tipos-habitacion/<int:pk>/editar/', views.ActualizarTipo.as_view(), name='actualizar_tipo'),
    path('hoteles/', views.ListadoHoteles.as_view(), name='listado_hoteles'),
    path('hoteles/crear/', views.CrearHotel.as_view(), name='crear_hotel'),
    path('hoteles/<int:pk>/editar/', views.ActualizarHotel.as_view(), name='actualizar_hotel'),
    path('huespedes/', views.ListadoHuespedes.as_view(), name='listado_huespedes'),
    path('huespedes/crear/', views.CrearHuesped.as_view(), name='crear_huesped'),
    path('huespedes/<int:pk>/editar/', views.ActualizarHuesped.as_view(), name='actualizar_huesped'),
    path('reservas/', views.ListadoReservas.as_view(), name='listado_reservas'),
    path('reservas/crear/', views.CrearReserva.as_view(), name='crear_reserva'),
    path('reservas/<int:pk>/editar/', views.ActualizarReserva.as_view(), name='actualizar_reserva'),
    path('reservas/<int:pk>/detalle/', views.DetalleReserva.as_view(), name='detalle_reserva'),
    path('reservas/<int:pk>/eliminar/', views.EliminarReserva.as_view(), name='eliminar_reserva'),
    path('habitaciones/<int:pk>/cambiar_estado/', views.CambiarEstadoHabitacion.as_view(), name='cambiar_estado_habitacion'),
    path('tipos-habitacion/<int:pk>/cambiar_estado/', views.CambiarEstadoTipo.as_view(), name='cambiar_estado_tipo'),
    path('hoteles/<int:pk>/cambiar_estado/', views.CambiarEstadoHotel.as_view(), name='cambiar_estado_hotel'),
    path('huespedes/<int:pk>/cambiar_estado/', views.CambiarEstadoHuesped.as_view(), name='cambiar_estado_huesped'),
    path('reservas/<int:pk>/cambiar_estado/', views.CambiarEstadoReserva.as_view(), name='cambiar_estado_reserva'),
    path('tipos-habitacion/<int:pk>/detalle/', views.DetalleTipo.as_view(), name='detalle_tipo'),
    path('tipos-habitacion/<int:pk>/eliminar/', views.EliminarTipo.as_view(), name='eliminar_tipo'),
    path('hoteles/<int:pk>/detalle/', views.DetalleHotel.as_view(), name='detalle_hotel'),
    path('hoteles/<int:pk>/eliminar/', views.EliminarHotel.as_view(), name='eliminar_hotel'),
    path('huespedes/<int:pk>/detalle/', views.DetalleHuesped.as_view(), name='detalle_huesped'),
    path('huespedes/<int:pk>/eliminar/', views.EliminarHuesped.as_view(), name='eliminar_huesped'),
    path('estados-habitacion/', views.ListadoEstados.as_view(), name='listado_estados'),
    path('estados-habitacion/crear/', views.CrearEstado.as_view(), name='crear_estado'),
    path('estados-habitacion/<int:pk>/editar/', views.ActualizarEstado.as_view(), name='actualizar_estado'),
    path('estados-habitacion/<int:pk>/detalle/', views.DetalleEstado.as_view(), name='detalle_estado'),
    path('estados-habitacion/<int:pk>/eliminar/', views.EliminarEstado.as_view(), name='eliminar_estado'),
    path('estados-habitacion/<int:pk>/cambiar_estado/', views.CambiarEstadoEstado.as_view(), name='cambiar_estado_estado'),
    path('ubicaciones-habitacion/', views.ListadoUbicaciones.as_view(), name='listado_ubicaciones'),
    path('ubicaciones-habitacion/crear/', views.CrearUbicacion.as_view(), name='crear_ubicacion'),
    path('ubicaciones-habitacion/<int:pk>/editar/', views.ActualizarUbicacion.as_view(), name='actualizar_ubicacion'),
    path('ubicaciones-habitacion/<int:pk>/detalle/', views.DetalleUbicacion.as_view(), name='detalle_ubicacion'),
    path('ubicaciones-habitacion/<int:pk>/eliminar/', views.EliminarUbicacion.as_view(), name='eliminar_ubicacion'),
    path('ubicaciones-habitacion/<int:pk>/cambiar_estado/', views.CambiarEstadoUbicacion.as_view(), name='cambiar_estado_ubicacion'),
    path('direcciones/', views.ListadoDirecciones.as_view(), name='listado_direcciones'),
    path('direcciones/crear/', views.CrearDireccion.as_view(), name='crear_direccion'),
    path('direcciones/<int:pk>/editar/', views.ActualizarDireccion.as_view(), name='actualizar_direccion'),
    path('direcciones/<int:pk>/detalle/', views.DetalleDireccion.as_view(), name='detalle_direccion'),
    path('direcciones/<int:pk>/eliminar/', views.EliminarDireccion.as_view(), name='eliminar_direccion'),
    path('direcciones/<int:pk>/cambiar_estado/', views.CambiarEstadoDireccion.as_view(), name='cambiar_estado_direccion'),
    path('api/', include(router.urls)),
    path('habitaciones/', views.ListadoHabitaciones.as_view(), name='listado_habitaciones'),
    path('habitaciones/crear/', views.CrearHabitacion.as_view(), name='crear_habitacion'),
    path('habitaciones/<int:pk>/editar/', views.ActualizarHabitacion.as_view(), name='actualizar_habitacion'),
    path('habitaciones/<int:pk>/detalle/', views.DetalleHabitacion.as_view(), name='detalle_habitacion'),
    path('habitaciones/<int:pk>/eliminar/', views.EliminarHabitacion.as_view(), name='eliminar_habitacion'),
]
