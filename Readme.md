# Sistema de Gestión Clínica Dental (Django)

Este proyecto es parte del Portafolio del Módulo 6. Es una aplicación web para administrar pacientes y agendar citas odontológicas.

## Características de Django (Requerimiento Teórico)
Django es un framework de alto nivel para Python que facilita el desarrollo rápido y seguro.
1. **MTV (Modelo-Template-Vista):** Separa la lógica de datos, la interfaz de usuario y la lógica de control.
2. **Admin Interface:** Provee un panel de administración listo para usar.
3. **Seguridad:** Incluye protección contra SQL Injection, CSRF y XSS por defecto.
4. **ORM:** Permite interactuar con la base de datos usando objetos Python en lugar de SQL puro.

## Instalación
1. Clonar repositorio https://github.com/Pauw1/clinica_dental_M6.git
2. Activar entorno virtual.
3. `pip install django`
4. `python manage.py migrate`
5. `python manage.py createsuperuser`
6. `python manage.py runserver`

## Funcionalidades
- CRUD de Pacientes.
- Agendamiento de Citas vinculado al Doctor (Usuario).
- Sistema de Login/Logout.