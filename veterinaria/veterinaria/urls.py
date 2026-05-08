
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include([
        path('clientes/', include('apps.cliente.urls')),
        path('tratamientos/', include('apps.tratamiento.urls')),
        path('turno/', include('apps.turno.urls')),
    ])),


    path("api-auth/", include("rest_framework.urls")),
]
