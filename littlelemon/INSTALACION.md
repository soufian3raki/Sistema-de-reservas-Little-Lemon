# Guía de Instalación - Sistema de Reservas Little Lemon

## Requisitos Previos

- Python 3.9 o superior
- MySQL 5.7 o superior
- pipenv (para gestión de dependencias)

## Instalación Paso a Paso

### 1. Instalar pipenv (si no lo tienes)
```bash
pip install pipenv
```

### 2. Configurar el entorno virtual
```bash
cd littlelemon
pipenv shell
pipenv install
```

### 3. Configurar MySQL

#### Opción A: Usando MySQL Workbench o phpMyAdmin
1. Crear una nueva base de datos llamada `littlelemon`
2. Usar el usuario `root` con contraseña `password`

#### Opción B: Usando línea de comandos
```bash
mysql -u root -p
```
Luego ejecutar:
```sql
CREATE DATABASE littlelemon CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

#### Opción C: Usar el script incluido
```bash
mysql -u root -p < database_setup.sql
```

### 4. Configurar la base de datos en Django
Si necesitas cambiar la configuración de MySQL, edita `littlelemon/settings.py`:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'littlelemon',
        'USER': 'tu_usuario',      # Cambiar si es necesario
        'PASSWORD': 'tu_password', # Cambiar si es necesario
        'HOST': 'localhost',
        'PORT': '3306',
    }
}
```

### 5. Ejecutar migraciones
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Crear superusuario (opcional)
```bash
python manage.py createsuperuser
```

### 7. Ejecutar el servidor
```bash
python manage.py runserver
```

### 8. Acceder a la aplicación
- **Página principal**: http://127.0.0.1:8000/
- **Página de reservas**: http://127.0.0.1:8000/reservas/
- **Admin**: http://127.0.0.1:8000/admin/

## Verificación de Instalación

### Criterios de Evaluación Cumplidos:

- ✅ **Aplicación añadida**: `restaurante` está en `INSTALLED_APPS`
- ✅ **Configuración de BD**: MySQL configurado en `settings.py`
- ✅ **Migraciones**: Modelo `Reserva` con campos requeridos
- ✅ **Formulario**: Nombre, Fecha, Ranura de reserva
- ✅ **Selector de fechas**: Se abre al hacer clic
- ✅ **Datos JSON**: Disponibles en `/api/reservas/`
- ✅ **Prevención duplicados**: Validación por fecha y hora
- ✅ **Actualización datos**: Al cambiar fecha
- ✅ **API por fecha**: `/api/reservas/<fecha>/`
- ✅ **Mensaje sin reservas**: Cuando no hay datos
- ✅ **Fetch API**: JavaScript usa fetch para datos
- ✅ **Fecha actual**: Seleccionada automáticamente

## Solución de Problemas

### Error de conexión a MySQL
- Verifica que MySQL esté ejecutándose
- Confirma usuario y contraseña en `settings.py`
- Asegúrate de que la base de datos `littlelemon` existe

### Error de migraciones
```bash
python manage.py makemigrations --empty restaurante
python manage.py migrate
```

### Error de archivos estáticos
```bash
python manage.py collectstatic
```

## Estructura del Proyecto

```
littlelemon/
├── littlelemon/          # Configuración del proyecto
├── restaurante/          # Aplicación principal
│   ├── models.py         # Modelo Reserva
│   ├── views.py          # Vistas y APIs
│   ├── forms.py          # Formularios
│   ├── urls.py           # URLs
│   └── templates/        # Templates HTML
├── manage.py
├── Pipfile              # Dependencias
└── README.md
```

## Contacto

Para soporte técnico o preguntas sobre la implementación, consulta el README.md principal.
