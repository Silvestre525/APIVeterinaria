#app/turno/services.py
from datetime import date
from django.core.exceptions import ValidationError
from .models import Turno

def crear_turno_veterinaria(fecha, cliente, tratamientos):

    if fecha < date.today():
        raise ValidationError("No puedes agendar un turno en el pasado")
    turno = Turno.objects.create(fecha=fecha, cliente=cliente)

    turno.tratamientos.set(tratamientos)

    print(f"Simulando envio de mail a {cliente.nombre}: Tu turno el {fecha} esta confirmado")

    return turno