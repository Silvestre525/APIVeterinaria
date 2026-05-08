from rest_framework import serializers
from .models import Turno

class TurnoWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Turno
        fields = ['id','fecha','cliente','tratamientos']

class TurnoReadSerializer(serializers.ModelSerializer):
    nombre_dueño = serializers.StringRelatedField(source='cliente',read_only=True) #SlugRelatedField para hacer los mismo pero en un Write
    tratamientos = serializers.StringRelatedField(many=True,read_only=True)
    class Meta:
        model = Turno
        fields = ['fecha','nombre_dueño','tratamientos']


