from django.db import models
from ..cliente.models import Cliente

# Create your models here.

class Mascota(models.Model):
    nombre = models.CharField(max_length=50)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)

