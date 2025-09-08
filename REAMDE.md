# Iniciar proyecto
### Crear y activar entorno virtual
python -m venv env
source env/bin/activate  # Linux/Mac
env\Scripts\activate     # Windows

### Instalar Django + DRF + psycopg2 (driver PostgreSQL)
pip install django djangorestframework psycopg2-binary

### Crear el proyecto
django-admin startproject backend

cd backend

### Crear la app principal
python manage.py startapp core

## Después hay que crear la base de datos en PostgreSQL

# Configuración de la BD

CREATE USER mi_admin WITH PASSWORD 'admin1234';
ALTER ROLE mi_admin SET client_encoding TO 'UTF8';
ALTER ROLE mi_admin SET default_transaction_isolation TO 'read committed';
ALTER ROLE mi_admin SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE school_system TO mi_admin;

ALTER USER mi_admin CREATEDB;
GRANT ALL PRIVILEGES ON DATABASE school_system TO mi_admin;
GRANT ALL ON SCHEMA public TO mi_admin

## En settings.py poner:
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'mi_base',
        'USER': 'mi_user',
        'PASSWORD': 'contraseña_de_mi_user',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}


# Instalar dentro del proyecto backend

pip install djangorestframework
pip install psycopg2-binary -> conector para PostgreSQL

**Hay que poner dentro de INSTALED_APP en setings.py lo siguiente**
INSTALLED_APPS = [
    ...
    'rest_framework',
    'core'
]


# Cómo entrar en el env de django
´
$ env\Scripts\activate
´ 
 
# Serializers: son los que convierten el modelo de python en un JSON y viseversa

# Para deployar leer
WARNING: This is a development server. Do not use it in a production setting. Use a production WSGI or ASGI server instead.
For more information on production servers see: https://docs.djangoproject.com/en/5.2/howto/deployment/

Uno de los superadmin es
{
  "username": "charoL",
  "password": "Charo1234"
}

Para poder hacer consultas a los enpoints, tengo que tener el access token,


Para el frontend:
React + Vite (más liviano y moderno que Create React App).

React Router para navegar entre pantallas.

Axios para hablar con tu API de Django.

# crear proyecto con vite
npm create vite@latest frontend -- --template react

cd frontend

# instalar dependencias
npm install react-router-dom axios tailwindcss postcss autoprefixer

# inicializar tailwind
npx tailwindcss init -p
