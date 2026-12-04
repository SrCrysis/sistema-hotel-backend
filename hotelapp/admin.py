from django.contrib import admin

from .models import Pais, Region, Provincia, Comuna, Direccion
from .models import Hotel, TipoHabitacion, EstadoHabitacion, UbicacionHabitacion
from .models import Huesped, Habitacion, Reserva

# Register your models here.
admin.site.register(Pais)
admin.site.register(Region)
admin.site.register(Provincia)
admin.site.register(Comuna)
admin.site.register(Direccion)
admin.site.register(Hotel)
admin.site.register(TipoHabitacion)
admin.site.register(EstadoHabitacion)
admin.site.register(UbicacionHabitacion)
admin.site.register(Huesped)
admin.site.register(Habitacion)
admin.site.register(Reserva)
