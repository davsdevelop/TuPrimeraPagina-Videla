# 📚 Gestor de Biblioteca - Pre-entrega CoderHouse #3

Este es un proyecto web desarrollado con Django aplicando el patrón MVT (Model-View-Template). Permite la gestión básica de una biblioteca.

## Funcionalidades y Orden de Prueba

Para evaluar correctamente este proyecto, te sugiero seguir este orden:

1. **Página de Inicio (`/`)**: Menú de navegación principal utilizando herencia de plantillas (`base.html`).
2. **Añadir Libro (`/registrar-libro/`)**: Formulario para insertar datos en el modelo `Libro`.
3. **Añadir Socio (`/registrar-socio/`)**: Formulario para insertar datos en el modelo `Socio`.
4. **Préstamos (`/registrar-prestamo/`)**: Formulario para insertar datos en el modelo `Prestamo`.
5. **Buscador (`/buscar-libro/`)**: Formulario que utiliza el método GET para buscar un libro por su título (o parte de él) en la base de datos, arrojando resultados dinámicos.

## 🛠️ Tecnologías Utilizadas
* Python 3
* Django
* SQLite3 (Base de datos por defecto)
* HTML5 / CSS3 (Integrado en templates)

## ⚙️ Cómo ejecutar el proyecto
1. Activar el entorno virtual: `source venv/bin/activate` (Mac/Linux)
2. Instalar dependencias (Django).
3. Ejecutar el servidor: `python manage.py runserver`