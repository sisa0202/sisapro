from django.apps import AppConfig

class AuthConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'user_auth'
    verbose_name = "Gestión de Usuarios"
    
    # ready() comentado hasta que crees signals.py
    # def ready(self):
    #     import user_auth.signals  # Descomenta cuando necesites señales