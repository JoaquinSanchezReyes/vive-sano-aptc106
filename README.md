# Panel Clínico Vive Sano - Sistema de Gestión de Heridas

Plataforma web administrativa desarrollada en Django para el seguimiento clínico de pacientes, control de evolución de heridas e inventario de insumos, diseñada para integrarse mediante API REST con la aplicación móvil de enfermería en terreno.

## Requisitos Previos
- Python 3.10 o superior
- Git

## Instalación y Despliegue Local
1. Clonar este repositorio:
   `git clone <URL_DE_TU_REPOSITORIO>`
2. Crear y activar el entorno virtual:
   - Windows (PowerShell): `python -m venv venv` y `.\venv\Scripts\activate`
   - Linux/Mac: `python3 -m venv venv` y `source venv/bin/activate`
3. Instalar dependencias:
   `pip install -r requierements.txt`
4. Ejecutar migraciones de base de datos:
   `python manage.py makemigrations`
   `python manage.py migrate`
5. Crear usuario administrador:
   `python manage.py createsuperuser`
6. Iniciar servidor local:
   `python manage.py runserver`