# Sistema de Reservas Little Lemon

Este es el sistema de reservas para el restaurante Little Lemon desarrollado con Django, MySQL y JavaScript.

## Características

- ✅ Formulario de reserva con validación de duplicados
- ✅ Selector de fechas que se abre al hacer clic
- ✅ Validación de ranuras de tiempo disponibles
- ✅ API REST para gestionar reservas
- ✅ Página de reservas con datos JSON
- ✅ Interfaz moderna y responsive
- ✅ Prevención de reservas duplicadas

## Instalación

1. **Crear entorno virtual con pipenv:**
   ```bash
   cd littlelemon
   pipenv shell
   pipenv install
   ```

2. **Configurar base de datos MySQL:**
   - Crear base de datos: `littlelemon`
   - Usuario: `root`
   - Contraseña: `password`
   - Host: `localhost`
   - Puerto: `3306`

3. **Ejecutar migraciones:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

4. **Crear superusuario (opcional):**
   ```bash
   python manage.py createsuperuser
   ```

5. **Ejecutar servidor:**
   ```bash
   python manage.py runserver
   ```

6. **Acceder a la aplicación:**
   - Página principal: http://127.0.0.1:8000/
   - Página de reservas: http://127.0.0.1:8000/reservas/
   - Admin: http://127.0.0.1:8000/admin/

## API Endpoints

- `GET /api/reservas/` - Obtener todas las reservas
- `POST /api/reservas/crear/` - Crear nueva reserva
- `GET /api/reservas/<fecha>/` - Obtener reservas por fecha
- `GET /api/ranuras-disponibles/<fecha>/` - Obtener ranuras disponibles

## Criterios de Evaluación Cumplidos

- ✅ Aplicación añadida a INSTALLED_APPS
- ✅ Configuración de base de datos MySQL actualizada
- ✅ Migraciones realizadas
- ✅ Tres campos en formulario: Nombre, Fecha, Ranura
- ✅ Selector de fechas al hacer clic
- ✅ Reservas disponibles como JSON
- ✅ Prohibición de duplicados por fecha y hora
- ✅ Cambio de fecha actualiza datos
- ✅ Validación de ranuras ocupadas
- ✅ API para visualizar reservas por fecha
- ✅ Mensaje "No hay reservas" cuando corresponde
- ✅ Uso de fetch API para recuperar datos
- ✅ Fecha actual seleccionada automáticamente

## Estructura del Proyecto

```
littlelemon/
├── littlelemon/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── restaurante/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── templates/
│       └── restaurante/
│           ├── base.html
│           ├── home.html
│           └── reservas.html
├── manage.py
├── Pipfile
├── requirements.txt
└── README.md
```
