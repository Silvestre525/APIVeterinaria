from django.db import models
from ..mascota.models import Mascota

# Create your models here.
class EstadiaGuardia(models.Model):
    fecha_ingreso = models.DateField(("fecha_ingreso"), auto_now=False, auto_now_add=False)
    fecha_egreso = models.DateField(("fecha_egreso"), auto_now=False, auto_now_add=False)
    precio_total = models.DecimalField(("precio_total"), max_digits=10, decimal_places=2)
    mascota = models.ForeignKey(Mascota, on_delete=models.CASCADE)


