from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'), # La ruta vacía '' es la página principal
    path('registrar-libro/', views.registrar_libro, name='registrar_libro'),
    path('registrar-socio/', views.registrar_socio, name='registrar_socio'),
    path('registrar-prestamo/', views.registrar_prestamo, name='registrar_prestamo'),
    path('buscar-libro/', views.buscar_libro, name='buscar_libro'),
]