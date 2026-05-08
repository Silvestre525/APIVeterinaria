from .models import EstadiaGuardia

def registrar_estadia(mascota, fecha_ingreso, fecha_egreso):

    diferencia = (fecha_egreso - fecha_ingreso).days

    precio_total = 5_000 * diferencia

    nueva_estadia = EstadiaGuardia.objects.create(
        fecha_ingreso = fecha_ingreso,
        fecha_egreso = fecha_egreso,
        precio_total = precio_total,
        mascota = mascota
    )

    return nueva_estadia
