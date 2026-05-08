from django.db import models
from apps.cliente.models import Cliente
from apps.tratamiento.models import Tratamiento

class Turno(models.Model):
    fecha = models.DateField()
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    tratamientos = models.ManyToManyField(Tratamiento)