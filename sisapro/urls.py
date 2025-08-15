from django.contrib import admin
from django.urls import path, include
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Página principal
    path('', TemplateView.as_view(template_name='home.html'), name='home'),
    
    # Panel de administración
    path('admin/', admin.site.urls),
    
    # Autenticación (login/registro)
    path('auth/', include('user_auth.urls')),
    
    # Herramientas (convertidor, calculadora, calendario)
    path('tools/', include('tools.urls')),  # ¡Esta línea es esencial para tus herramientas!
    
    # URLs para archivos estáticos (solo desarrollo)
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Configuración para archivos multimedia (opcional)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)