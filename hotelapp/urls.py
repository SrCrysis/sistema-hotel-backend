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
    path('api/', include(router.urls)),
    path('habitaciones/', views.ListadoHabitaciones.as_view(), name='listado_habitaciones'),
    path('habitaciones/crear/', views.CrearHabitacion.as_view(), name='crear_habitacion'),
    path('habitaciones/<int:pk>/editar/', views.ActualizarHabitacion.as_view(), name='actualizar_habitacion'),
    path('habitaciones/<int:pk>/detalle/', views.DetalleHabitacion.as_view(), name='detalle_habitacion'),
    path('habitaciones/<int:pk>/eliminar/', views.EliminarHabitacion.as_view(), name='eliminar_habitacion'),
]
