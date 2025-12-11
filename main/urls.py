from django.urls import path, include
from rest_framework.routers import DefaultRouter
from main.views import StudioViewSet

# Création du routeur
router = DefaultRouter()
router.register(r'studios', StudioViewSet)

# Définition des URLs
urlpatterns = [
    path('', include(router.urls)),
]
