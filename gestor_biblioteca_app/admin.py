from django.contrib import admin
from .models import Libro, Socio, Prestamo

admin.site.register(Libro)
admin.site.register(Socio)
admin.site.register(Prestamo)