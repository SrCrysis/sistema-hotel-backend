from rest_framework import serializers

from .models import Pais, Region, Provincia, Comuna, Direccion
from .models import Hotel, TipoHabitacion, EstadoHabitacion, UbicacionHabitacion
from .models import Huesped, Habitacion, Reserva


class PaisSerializer(serializers.ModelSerializer):
    class Meta:
        model = Pais
        fields = '__all__'


class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = '__all__'


class ProvinciaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Provincia
        fields = '__all__'


class ComunaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comuna
        fields = '__all__'


class DireccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Direccion
        fields = '__all__'


class HotelSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = '__all__'


class TipoHabitacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoHabitacion
        fields = '__all__'


class EstadoHabitacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = EstadoHabitacion
        fields = '__all__'


class UbicacionHabitacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = UbicacionHabitacion
        fields = '__all__'


class HuespedSerializer(serializers.ModelSerializer):
    class Meta:
        model = Huesped
        fields = '__all__'


class HabitacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Habitacion
        fields = '__all__'


class ReservaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Reserva
        fields = '__all__'
