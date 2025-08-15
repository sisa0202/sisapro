#!/bin/sh

# Aplica migraciones
python manage.py migrate

# Crea superusuario si no existe
echo "from django.contrib.auth import get_user_model; \
User = get_user_model(); \
User.objects.filter(username='Samuel').exists() or \
User.objects.create_superuser('Samuel', 'samuel@example.com', 'Ignacio.0293')" \
| python manage.py shell

# Carga vehículos al inventario
python manage.py shell -c "exec(open('populate_vehicles.py').read())"

# Ejecuta el servidor
python manage.py runserver 0.0.0.0:8000
