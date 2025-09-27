#!/usr/bin/env python
"""
Script de configuración para el Sistema de Reservas Little Lemon
"""

import os
import sys
import subprocess
import django
from django.core.management import execute_from_command_line

def run_command(command, description):
    """Ejecutar un comando y mostrar el resultado"""
    print(f"\n🔄 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completado exitosamente")
        if result.stdout:
            print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error en {description}:")
        print(e.stderr)
        return False

def main():
    """Función principal de configuración"""
    print("🍋 Configurando Sistema de Reservas Little Lemon")
    print("=" * 50)
    
    # Verificar que estamos en el directorio correcto
    if not os.path.exists('manage.py'):
        print("❌ Error: No se encontró manage.py. Asegúrate de estar en el directorio del proyecto.")
        sys.exit(1)
    
    # Configurar Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'littlelemon.settings')
    django.setup()
    
    # Crear migraciones
    if not run_command('python manage.py makemigrations', 'Creando migraciones'):
        sys.exit(1)
    
    # Aplicar migraciones
    if not run_command('python manage.py migrate', 'Aplicando migraciones'):
        print("⚠️  Advertencia: No se pudieron aplicar las migraciones.")
        print("   Asegúrate de que MySQL esté configurado correctamente.")
        print("   Revisa la configuración en settings.py")
    
    # Recopilar archivos estáticos
    run_command('python manage.py collectstatic --noinput', 'Recopilando archivos estáticos')
    
    print("\n🎉 Configuración completada!")
    print("\n📋 Próximos pasos:")
    print("1. Configura MySQL con la base de datos 'littlelemon'")
    print("2. Ejecuta: python manage.py runserver")
    print("3. Visita: http://127.0.0.1:8000/")
    print("\n📚 Documentación completa en README.md")

if __name__ == '__main__':
    main()
