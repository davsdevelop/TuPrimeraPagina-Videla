from django.db import models

class Libro(models.Model):
    titulo = models.CharField(max_length=100)
    autor = models.CharField(max_length=100)
    genero = models.CharField(max_length=50)
    anio_publicacion = models.IntegerField()

    def __str__(self):
        return f"{self.titulo} - {self.autor}"
    



class Socio(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField()
    numero_socio = models.IntegerField()

    def __str__(self):
        return f"{self.nombre} {self.apellido} (Socio #{self.numero_socio})"
    

    

class Prestamo(models.Model):
    titulo_libro = models.CharField(max_length=100)
    numero_socio = models.IntegerField()
    fecha_prestamo = models.DateField()
    entregado = models.BooleanField(default=False)

    def __str__(self):
        estado = "Entregado" if self.entregado else "Pendiente"
        return f"Libro: {self.titulo_libro} | Estado: {estado}"