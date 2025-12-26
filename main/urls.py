from django.urls import path, include
from rest_framework.routers import DefaultRouter
from main.views import MediaViewSet, StudioViewSet, PhotographySetViewSet, DefaultWeeklyAvailabilityViewSet

# Création du routeur
router = DefaultRouter()
router.register(r'studios', StudioViewSet)
router.register(r'decos', PhotographySetViewSet)
router.register(r'availability', DefaultWeeklyAvailabilityViewSet)
router.register(r'medias', MediaViewSet )

# Définition des URLs
urlpatterns = [
    path('', include(router.urls)),
]
