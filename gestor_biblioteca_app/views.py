from django.shortcuts import render
from .models import Libro, Socio, Prestamo
from .forms import LibroForm, SocioForm, PrestamoForm, BuscarLibroForm

# Vista para la página de inicio
def inicio(request):
    return render(request, "app/inicio.html")


# Vista para registrar un nuevo libro
def registrar_libro(request):
    if request.method == "POST":
        mi_formulario = LibroForm(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            libro = Libro(
                titulo=info["titulo"], 
                autor=info["autor"], 
                genero=info["genero"], 
                anio_publicacion=info["anio_publicacion"]
            )
            libro.save() # Guarda en la BD
            return render(request, "app/inicio.html", {"mensaje": "¡Libro registrado con éxito!"})
    else:
        mi_formulario = LibroForm() # Formulario vacío para mostrar por primera vez
    
    return render(request, "app/registrar_libro.html", {"formulario": mi_formulario})



# Vista para registrar un socio
def registrar_socio(request):
    if request.method == "POST":
        mi_formulario = SocioForm(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            socio = Socio(
                nombre=info["nombre"],
                apellido=info["apellido"],
                email=info["email"],
                numero_socio=info["numero_socio"]
            )
            socio.save()
            return render(request, "app/inicio.html", {"mensaje": "¡Socio registrado con éxito!"})
    else:
        mi_formulario = SocioForm()
    
    return render(request, "app/registrar_socio.html", {"formulario": mi_formulario})




# Vista para registrar un préstamo
def registrar_prestamo(request):
    if request.method == "POST":
        mi_formulario = PrestamoForm(request.POST)
        if mi_formulario.is_valid():
            info = mi_formulario.cleaned_data
            prestamo = Prestamo(
                titulo_libro=info["titulo_libro"],
                numero_socio=info["numero_socio"],
                fecha_prestamo=info["fecha_prestamo"],
                entregado=info["entregado"]
            )
            prestamo.save()
            return render(request, "app/inicio.html", {"mensaje": "¡Préstamo registrado con éxito!"})
    else:
        mi_formulario = PrestamoForm()
    
    return render(request, "app/registrar_prestamo.html", {"formulario": mi_formulario})




# Vista para buscar libros
def buscar_libro(request):
    if request.method == "GET":
        titulo_buscado = request.GET.get("titulo")
        if titulo_buscado:
            # Busca libros que contengan la palabra ingresada (icontains ignora mayúsculas/minúsculas)
            libros = Libro.objects.filter(titulo__icontains=titulo_buscado)
            return render(request, "app/resultados_busqueda.html", {"libros": libros, "busqueda": titulo_buscado})
    
    mi_formulario = BuscarLibroForm()
    return render(request, "app/buscar_libro.html", {"formulario": mi_formulario})