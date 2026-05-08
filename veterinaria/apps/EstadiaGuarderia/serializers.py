from rest_framework import serializers
from .models import EstadiaGuardia


class WriteEstadiaGuardiaSerializers(serializers.ModelSerializer):
    class Meta:
        model = EstadiaGuardia
        fields = ['mascota','fecha_ingreso','fecha_egreso']


class ReadEstadiaGuardiaSerializers(serializers.ModelSerializer):
    nombre_mascota = serializers.StringRelatedField(source='mascota', read_only=True)

    class Meta:
        model = EstadiaGuardia
        fields = ['nombre_mascota','fecha_ingreso','fecha_egreso', 'precio_total']
