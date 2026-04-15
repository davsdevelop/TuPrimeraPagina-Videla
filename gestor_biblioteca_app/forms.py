from django import forms

class LibroForm(forms.Form):
    titulo = forms.CharField(max_length=100)
    autor = forms.CharField(max_length=100)
    genero = forms.CharField(max_length=50)
    anio_publicacion = forms.IntegerField(label="Año de Publicación")

class SocioForm(forms.Form):
    nombre = forms.CharField(max_length=100)
    apellido = forms.CharField(max_length=100)
    email = forms.EmailField()
    numero_socio = forms.IntegerField(label="Número de Socio")

class PrestamoForm(forms.Form):
    titulo_libro = forms.CharField(max_length=100)
    numero_socio = forms.IntegerField(label="Número de Socio")
    fecha_prestamo = forms.DateField(
        label="Fecha de Préstamo", 
        widget=forms.DateInput(attrs={'type': 'date'}) # Esto mostrará un calendario en el HTML
    )
    entregado = forms.BooleanField(required=False)

class BuscarLibroForm(forms.Form):
    titulo = forms.CharField(max_length=100, required=False, label="Título del Libro")