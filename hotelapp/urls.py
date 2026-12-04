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
    path('api/', include(router.urls)),
    path('habitaciones/', views.ListadoHabitaciones.as_view(), name='listado_habitaciones'),
    path('habitaciones/crear/', views.CrearHabitacion.as_view(), name='crear_habitacion'),
    path('habitaciones/<int:pk>/editar/', views.ActualizarHabitacion.as_view(), name='actualizar_habitacion'),
    path('habitaciones/<int:pk>/detalle/', views.DetalleHabitacion.as_view(), name='detalle_habitacion'),
    path('habitaciones/<int:pk>/eliminar/', views.EliminarHabitacion.as_view(), name='eliminar_habitacion'),
]
