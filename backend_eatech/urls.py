from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static 


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('main.urls')),
    path('api/auth/', include('users.urls')),
]

# En développement (DEBUG=True), servir les media et static files
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# PRODUCTION: Nginx/Apache doit servir les fichiers depuis:
# - STATIC_ROOT (après: python manage.py collectstatic)
# - MEDIA_ROOT
