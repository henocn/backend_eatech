from django.urls import path, include
from rest_framework.routers import DefaultRouter
from main.views import StudioViewSet, PhotographySetViewSet

# Création du routeur
router = DefaultRouter()
router.register(r'studios', StudioViewSet)
router.register(r'decos', PhotographySetViewSet)

# Définition des URLs
urlpatterns = [
    path('', include(router.urls)),
]
