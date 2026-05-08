from rest_framework import viewsets
from .serializers import ReadEstadiaGuardiaSerializers, WriteEstadiaGuardiaSerializers
from .models import EstadiaGuardia
from rest_framework import status
from rest_framework.response import Response
from .services import registrar_estadia

class EstadiaViewSet(viewsets.ModelViewSet):
    def get_serializer_class(self):
        if self.action in ['list','retrieve']:
            return ReadEstadiaGuardiaSerializers
        return WriteEstadiaGuardiaSerializers


    def get_queryset(self):
        qs = EstadiaGuardia.objects.all()
        if self.action in ['list','retrieve']:
            return qs.select_related('mascota')
        return qs

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data = request.data)
        serializer.is_valid(raise_exception=True)

        try:
            nueva_estadia = registrar_estadia(
                mascota = serializer.validated_data['mascota'],
                fecha_ingreso = serializer.validated_data['fecha_ingreso'],
                fecha_egreso = serializer.validated_data['fecha_egreso']
            )
            respuesta_serializer = ReadEstadiaGuardiaSerializers(nueva_estadia)

            return Response(respuesta_serializer.data, status=status.HTTP_201_CREATED)
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

