from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.response import Response
from django.core.exceptions import ValidationError
from .models import Turno
from .serializers import TurnoReadSerializer, TurnoWriteSerializer
from .services import crear_turno_veterinaria


class TurnoViewSet(viewsets.ModelViewSet):

    def get_serializer_class(self):
        if self.action in ['list','retrieve']:
            return TurnoReadSerializer
        return TurnoWriteSerializer

    def get_queryset(self):
        qs = Turno.objects.all()

        if self.action in ['list','retrieve']:
            return qs.select_related('cliente').prefetch_related('tratamientos')

        return qs

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            nuevo_turno = crear_turno_veterinaria(
                fecha=serializer.validated_data['fecha'],
                cliente=serializer.validated_data['cliente'],
                tratamientos=serializer.validated_data['tratamientos']
            )
            respuesta_serializer = TurnoReadSerializer(nuevo_turno)

            return Response(respuesta_serializer.data, status=status.HTTP_201_CREATED)
        except ValidationError as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)