from django.db import models

class Tratamiento(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return f"nombre: {self.nombre}"